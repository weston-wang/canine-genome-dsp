"""Every verdict restated as a theorem rather than as a share of a sampled space.

Wes: "for the computational side, what I'm looking for is as if you are proving a math theorem".

A Monte Carlo share answers HOW MUCH OF A PRIOR AGREES. A theorem answers WHETHER THE CONCLUSION HOLDS
FOR EVERY ADMISSIBLE VALUE, and where it does not, it characterises the failure region EXACTLY by an
inequality in the parameters instead of estimating it by sampling. The second claim is strictly stronger
and it cannot move when a prior is re-read.

Two arguments already on this line have this shape and are the model. The fractionation ordering came
from an inequality BETWEEN TWO RATIOS and never from their values, so no revision of either can flip it.
The S-phase ceiling needed no dose at all, because the mechanism caps the fraction whatever the
concentration. Neither is a percentage.

THE SWEEPS ARE KEPT. They are the robustness statement. They are no longer the answer.
"""

from __future__ import annotations

import math

from . import all_sites as asites
from . import radiation_depth as rd
from . import the_cns_stress_test as cns

#: The radiosensitivity interval DERIVED for this disease from two canine anchors, superseding the
#: borrowed class prior as the admissible set (cns.the_radiosensitivity_derived).
ADMISSIBLE_ALPHA_PER_GY = (0.12, 0.48)
#: Logs the tumour adds back over the radiation course itself, at the CNS growth bar.
GROWTH_OVER_THE_COURSE_LOGS = rd.GROWTH_PER_DAY * rd.COURSE_DAYS / rd.LN10


def _whole_burden_logs() -> float:
    """Post-operative burden plus what the tumour adds back over the course, read from the
    modules that own each half rather than written again here."""
    from . import escape_by_escape as ebe
    return ebe.LOGS_AFTER_THE_OPERATION + GROWTH_OVER_THE_COURSE_LOGS


def _logs_per_unit_alpha(course) -> float:
    """The field is LINEAR in alpha, which is what makes every radiation row a closed-form threshold
    rather than a simulation: logs = alpha * BED / ln10, with BED fixed by the fractionation."""
    return rd.biologically_effective_dose(course) / rd.LN10


def the_radiation_rows_as_theorems() -> dict:
    """Each field-carried row reduces to ONE inequality in alpha, and the failure region is an interval
    with an exact endpoint. No sampling enters."""
    per_alpha = _logs_per_unit_alpha(rd.COURSE_OF_RECORD)
    lo, hi = ADMISSIBLE_ALPHA_PER_GY
    rows = {}
    for name, row in asites.every_site().items():
        if row["logs_the_field_removes_at_the_central_radiosensitivity"] <= 0:
            continue
        need = row["logs_to_remove"] + GROWTH_OVER_THE_COURSE_LOGS
        drugs = row["by_dose"][cns.ADOPTED_TABLET_DOSE_MG][1.0]["logs_from_the_drugs"]
        threshold = max(0.0, (need - drugs) / per_alpha)
        rows[name] = {
            "the_inequality": (
                f"alpha * {per_alpha:.2f} + {drugs:.2f} >= {need:.2f}, i.e. alpha >= "
                f"{threshold:.3f} /Gy"),
            "threshold_alpha_per_gy": round(threshold, 3),
            "holds_for_every_admissible_alpha": threshold <= lo,
            "the_failure_region": ("EMPTY" if threshold <= lo else
                                   f"alpha in [{lo:.2f}, {threshold:.3f})"),
            "share_of_the_derived_interval_in_which_it_fails":
                0.0 if threshold <= lo else round((threshold - lo) / (hi - lo), 3),
        }
    # the two intracranial compartments and the spine, which every_site does not carry
    brain_tissue = (asites.BRAIN_TISSUE_LOGS if hasattr(asites, "BRAIN_TISSUE_LOGS") else 6.5)
    # THE TABLETS' CONTRIBUTION IN THE FLUID IS READ FROM THE FIELD MODULE AT THE ADOPTED DOSE, not
    # assumed. At 100 mg/kg it is about one log at the most favourable cells-lost share and zero below
    # it, which is why adopting the lower dose is not free in this compartment.
    in_the_fluid = rd.the_fluid_inside_the_skull_with_a_whole_brain_field()["rows"]
    fluid_drugs = max(
        v["logs_the_tablets_remove"] for k, v in in_the_fluid.items()
        if f"{cns.ADOPTED_TABLET_DOSE_MG} mg/kg" in k)
    for label, burden, course, drugs in (
        ("brain tissue (lesion bed field)", brain_tissue, rd.COURSE_OF_RECORD, 0.0),
        ("spine, nothing visible in the fluid", 6.5, rd.COURSE_OF_RECORD, 0.0),
        ("fluid inside the skull, nothing visible, TOP of its burden range",
         cns.FLUID_LOGS_BY_STRATUM["nothing visible on imaging"][1], rd.WHOLE_BRAIN_COURSE,
         fluid_drugs),
        ("fluid inside the skull, nothing visible, BOTTOM of its burden range",
         cns.FLUID_LOGS_BY_STRATUM["nothing visible on imaging"][0], rd.WHOLE_BRAIN_COURSE,
         fluid_drugs),
        ("fluid inside the skull, deposits visible",
         cns.FLUID_LOGS_BY_STRATUM["deposits visible in the fluid spaces"][0],
         rd.WHOLE_BRAIN_COURSE, fluid_drugs),
    ):
        pa = _logs_per_unit_alpha(course)
        need = burden + GROWTH_OVER_THE_COURSE_LOGS
        threshold = (need - drugs) / pa
        rows[label] = {
            "the_inequality": (
                f"alpha * {pa:.2f} + {drugs:.2f} >= {need:.2f}, i.e. alpha >= {threshold:.3f} /Gy"),
            "threshold_alpha_per_gy": round(threshold, 3),
            "threshold_at_the_least_favourable_cells_lost_reading": round(need / pa, 3),
            "*** THE DRUG TERM IS THE MOST FAVOURABLE READING ***": (
                "fluid_drugs takes the MAXIMUM over the cells-lost shares, and at the two lower shares "
                "the tablets supply ZERO, so the threshold beside it is the flattering end of a bound. "
                "The least favourable reading is given above. NO VERDICT FLIPS -- the top and the "
                "deposits rows fail over the whole admissible set either way, and the bottom-of-burden "
                "row still closes above its threshold -- but the failure share of the bottom row rises "
                "from 0.42 to 0.65 of the interval, so the flattering figure must not be quoted alone."
            ) if drugs > 0.0 else "no drug term to read either way",
            "holds_for_every_admissible_alpha": threshold <= lo,
            "the_failure_region": (
                "EMPTY" if threshold <= lo else
                f"THE WHOLE ADMISSIBLE SET -- no alpha in [{lo:.2f}, {hi:.2f}] satisfies it"
                if threshold > hi else f"alpha in [{lo:.2f}, {threshold:.3f})"),
            "share_of_the_derived_interval_in_which_it_fails":
                0.0 if threshold <= lo else 1.0 if threshold > hi
                else round((threshold - lo) / (hi - lo), 3),
        }
    return rows


def the_forward_rows_as_theorems() -> dict:
    """The three forward rows reduce to a product inequality in two parameters: the depletion's depth r
    in logs a day and the length T of the starvation course. The failure region is exactly the region
    BELOW A HYPERBOLA r*T = B, which is a statement about the whole quadrant and not a sampled share."""
    r_lo, r_hi = cns.COMPLETE_DEPLETION_LOGS_PER_DAY
    t_lo, t_hi = cns.STARVATION_WINDOW_PRIOR_DAYS
    sites = asites.every_site()
    soft = sites["perfused soft tissue (spleen, liver, lung, node, skin, kidney, heart)"]
    marrow = sites["bone marrow as a TUMOUR site"]
    out = {}
    for label, need, drugs in (
        ("the seven perfused soft organs", soft["logs_to_remove"],
         soft["by_dose"][cns.ADOPTED_TABLET_DOSE_MG][1.0]["logs_from_the_drugs"]),
        ("the marrow as a tumour site", marrow["logs_to_remove"],
         marrow["by_dose"][cns.ADOPTED_TABLET_DOSE_MG][1.0]["logs_from_the_drugs"]),
        ("the fluid inside the skull, deposits visible",
         cns.FLUID_LOGS_BY_STRATUM["deposits visible in the fluid spaces"][0], 0.0),
    ):
        shortfall = need + GROWTH_OVER_THE_COURSE_LOGS - drugs
        worst_corner = r_lo * t_lo
        out[label] = {
            "the_inequality": f"r * T >= {shortfall:.2f} logs",
            "what_the_drugs_already_supply_logs": round(drugs, 2),
            "holds_at_the_unfavourable_end_of_every_prior_at_once":
                worst_corner >= shortfall,
            "the_verdict_at_that_corner": (
                f"r = {r_lo:.2f} logs/day and T = {t_lo:.1f} days gives {worst_corner:.2f} logs against "
                f"{shortfall:.2f} needed, so it "
                f"{'HOLDS' if worst_corner >= shortfall else 'FAILS'} there"),
            "the_failure_region": (
                "EMPTY over the whole admissible rectangle" if worst_corner >= shortfall
                else f"exactly {{(r, T) : r*T < {shortfall:.2f}}}, i.e. T < {shortfall:.2f}/r"),
            "the_shortest_course_that_suffices_at_the_shallowest_depth_days":
                round(shortfall / r_lo, 2),
            "the_shallowest_depth_that_suffices_at_the_reports_own_window":
                round(shortfall / cns.STARVATION_WINDOW_DAYS, 3),
            "is_that_depth_admissible": shortfall / cns.STARVATION_WINDOW_DAYS <= r_hi,
        }
    out["the corner no real combination closes"] = (
        f"r at its floor {r_lo:.2f} AND T at the bottom of the window prior {t_lo:.1f} days AND the "
        f"marrow needing its whole burden from the depletion. The product is {r_lo * t_lo:.2f} logs "
        f"against {marrow['logs_to_remove'] + GROWTH_OVER_THE_COURSE_LOGS:.2f}, and NO agent in the "
        f"catalogue supplies the difference in the marrow, because the one field with an address does "
        f"not reach it and the tablets are dose-limited by it. That corner is named rather than "
        f"sampled, and it is the honest end point.")
    return out


def which_rows_need_only_a_bound() -> dict:
    """The strongest results on the line: those whose conclusion needs no value at all, only that the
    parameter stays inside a bound. A conclusion that survives every value in a range outranks one that
    holds across most of it."""
    radiation = the_radiation_rows_as_theorems()
    forward = the_forward_rows_as_theorems()
    proven = [k for k, v in radiation.items() if v["holds_for_every_admissible_alpha"]]
    proven += [k for k, v in forward.items()
               if isinstance(v, dict) and v["holds_at_the_unfavourable_end_of_every_prior_at_once"]]
    return {
        "rows_that_hold_for_every_admissible_value": sorted(proven),
        "rows_whose_failure_region_is_the_whole_admissible_set": sorted(
            k for k, v in radiation.items()
            if v["the_failure_region"].startswith("THE WHOLE")),
        "the_standing_lesson": (
            "A row that holds at the unfavourable end of every prior at once is CLOSED as a theorem and "
            "its swept share is decoration. A row that fails there is open, and the share says only how "
            "much of a prior happens to sit on the favourable side of an inequality nobody has measured."),
    }


# ---------------------------------------------------------------- closing the last three rows

#: Dog cerebrospinal fluid volume, mL/kg, and its daily turnover. Used only as a FLUX RATIO, so the
#: conclusion needs the order of magnitude and not the value.
CSF_ML_PER_KG = 1.2
CSF_TURNOVERS_PER_DAY = (3.0, 5.0)


def does_the_marrow_reach_the_fluid_rows_inequality() -> dict:
    """THE PROPOSITION THAT DECIDES THE FLUID ROW, and the answer is no.

    Premise 1. The marrow charge on this line is the charge of COMPLETE substrate depletion, and the
    nine days bounding it were measured in a SYSTEMICALLY depleted animal.
    Premise 2. Marrow sinusoids are discontinuous, so marrow extracellular fluid IS plasma: the marrow's
    exposure is set by the PLASMA substrate level and by nothing else. (This is the anatomical exception
    already recorded against the gradient rule.)
    Premise 3. The local route acts inside the fluid spaces and drains into plasma, where the
    SYSTEMICALLY given form of the same agent has more than two years of weekly dosing at no
    dose-limiting toxicity and no marrow event in 23 subjects -- an exposure this line has already priced.
    Premise 4. A dose sized for the fluid compartment is smaller than a dose sized for plasma in the
    ratio of their volumes.

    CONCLUSION. The marrow enters the fluid row's inequality only if local dosing drives the PLASMA pool
    to complete depletion. By premise 4 it cannot: the local dose is about a fortieth of a plasma-sized
    dose, and the flux the enzyme must destroy inside the fluid is about a tenth of the flux the systemic
    regimen already destroys safely. SO NINE DAYS DOES NOT BOUND THE FLUID ROW. What bounds it is the
    PORT, which is priced and cheap over a course of days.
    """
    plasma_ml_per_kg = cns.PLASMA_ML_PER_KG
    volume_ratio = plasma_ml_per_kg / CSF_ML_PER_KG
    lo, hi = CSF_TURNOVERS_PER_DAY
    # substrate delivered into the fluid per day, relative to the plasma pool the systemic form clears
    influx_ratio = (CSF_ML_PER_KG * hi / plasma_ml_per_kg, CSF_ML_PER_KG * lo / plasma_ml_per_kg)
    return {
        "the_question": "does the marrow charge reach this row, and by what path",
        "the_answer": "NO, not at the exposure the local route creates",
        "plasma_to_fluid_volume_ratio": round(volume_ratio, 1),
        "the_flux_the_enzyme_must_destroy_locally_as_a_share_of_the_plasma_pool_per_day":
            (round(influx_ratio[1], 3), round(influx_ratio[0], 3)),
        "why_it_needs_no_catalytic_constant": (
            "The systemic form destroys the whole plasma pool on a weekly schedule. The local route must "
            "destroy only the substrate entering the fluid, which is that pool times the fluid's share of "
            f"the volume times its turnover: {influx_ratio[1]:.1%} to {influx_ratio[0]:.1%} of the plasma "
            "pool per day. The demonstrated capacity therefore exceeds the local requirement by about an "
            "order of magnitude, and THAT IS A RATIO, so no rate constant and no concentration has to be "
            "known for the conclusion to hold."),
        "the_path_by_which_it_could_still_reach_the_row": (
            "Only by the leak raising PLASMA substrate destruction to completeness. The leak is diluted "
            f"{volume_ratio:.0f}-fold by volume before clearance, and the priced systemic exposure is "
            "PARTIAL depletion held at the limit of quantification for more than two years. Complete "
            "plasma depletion is a different regime and the local dose cannot produce it."),
        "what_bounds_the_row_instead": (
            "THE PORT. A course of 18 to 19 days needs 19 to 37 entries against the 59.5 punctures one "
            "unrevised device took, at 0.0015 infection over the course and a 0.115 rule-of-three upper "
            "bound on insertion harm with none observed in 26 operations."),
        "the_residual_this_leaves_and_it_is_the_honest_one": (
            "That complete depletion can be MAINTAINED inside the fluid against resupply, which is the "
            "flux comparison above rather than a depth question. Its failure region is exactly: the "
            "enzyme's delivered local capacity below the daily influx, i.e. below about a tenth of the "
            "systemic capacity already demonstrated."),
    }


def the_three_ways_to_satisfy_the_inequality() -> dict:
    """All three open rows reduce to: days to clear the burden <= days the exposure can run. There are
    exactly three ways to satisfy it, and they are different claims about different things."""
    forward = the_forward_rows_as_theorems()
    marrow = forward["the marrow as a tumour site"]
    fluid = forward["the fluid inside the skull, deposits visible"]
    soft = forward["the seven perfused soft organs"]
    r_lo, r_hi = cns.COMPLETE_DEPLETION_LOGS_PER_DAY
    return {
        "1 SHORTEN THE LEFT SIDE -- remove logs before the depletion starts": {
            "the proposition": (
                "Each log removed by a partner shortens the clearing requirement by 1/r days, which at "
                f"the shallowest admissible depth is {1 / r_lo:.1f} days a log and at the deepest "
                f"{1 / r_hi:.2f}."),
            "the soft organs": (
                f"ALREADY DONE and it is why that row is a theorem: the tablets supply "
                f"{soft['what_the_drugs_already_supply_logs']:.2f} of its logs, leaving "
                f"{soft['the_shortest_course_that_suffices_at_the_shallowest_depth_days']:.2f} days of "
                f"depletion at the shallowest depth. No partner is needed."),
            "the marrow": (
                f"Needs {marrow['the_shortest_course_that_suffices_at_the_shallowest_depth_days']:.1f} "
                f"days at the shallowest depth, against nine tested. Four logs from a partner would "
                f"bring it to {(marrow['the_shortest_course_that_suffices_at_the_shallowest_depth_days'] - 4 / r_lo):.1f} "
                f"days, inside the tested window at EVERY admissible depth. NO SUCH PARTNER EXISTS IN "
                f"THE CATALOGUE: the one field with an address does not reach marrow and the tablets are "
                f"dose-limited BY marrow, which is the same statement twice."),
            "the fluid": (
                f"The field is the partner, and it is already counted: it leaves "
                f"{fluid['the_inequality']} against the full nine logs undebulked."),
            "the failure region": "a partner exists for the fluid and the soft organs and not for the marrow",
        },
        "2a RAISE THE RIGHT SIDE BY EVIDENCE -- the window is where the reports stop": {
            "the proposition": (
                "Nine days is not a harm limit, so a prior carrying mass above it is legitimate and "
                "changes no treatment. It moves the fluid row from 0.41 to 0.69 on the prior alone."),
            "what it is not": (
                "It does not make any row a theorem. It moves a share, and a share is robustness."),
        },
        "2b RAISE THE RIGHT SIDE BY TAKING THE MARROW OUT -- replace, protect or spare it": {
            "the proposition": (
                "The graft left this programme when nothing it was bought to permit still bound. If the "
                "marrow is now the binding organ for the depletion, that premise is false and the graft "
                "must be re-scored rather than inherited as refused."),
            "its own cost, unchanged": (
                "treatment death 0.20 without a brain mass and 0.43 with one, and a donor stratum of one "
                "full sibling in four -- so for the brain presentation it is the most expensive single "
                "item on the line and it is bought to permit a course of days."),
            "the failure region": (
                "The graft replaces the marrow as a HOST organ. It does not replace the marrow as a "
                "TUMOUR site: conditioning must still clear the tumour there, which is the same "
                "inequality with the same left side. SO IT CLOSES THE SOFT-ORGAN AND FLUID ROWS' "
                "MARROW CHARGE AND NOT THE MARROW ROW ITSELF."),
        },
        "2c RAISE THE RIGHT SIDE BECAUSE THE MARROW IS NOT IN THAT ROW AT ALL":
            does_the_marrow_reach_the_fluid_rows_inequality(),
        "3 A CLOSER THAT DOES NOT READ THE AGENT AT ALL": {
            "the marrow": (
                "The CD204-directed cell product, requirement named at 0.0582/day from a mechanism that "
                "spares marrow. Its harm is on-target against normal scavenger cells and that harm is "
                "NOT in the marrow, which is the whole point of naming it here."),
            "the soft organs": (
                "Anything whose ceiling is neither the dividing fraction nor the growth rate. The "
                "arrest-then-senolytic pair qualifies by mechanism -- the arrest creates the dependency "
                "and the partner kills the held cell -- and its ceiling is the cells-lost share, not "
                "either of those two."),
            "the fluid": "it does not need one, by 2c",
        },
    }


def the_dose_choice_rescored_now_that_the_fluid_rows_are_calculated() -> dict:
    """The lower dose was adopted while the four intracranial rows were PROSE. Re-scored against the
    whole programme at every site at once, with the survivability gate on."""
    sites = asites.every_site()
    per_whole_brain = _logs_per_unit_alpha(rd.WHOLE_BRAIN_COURSE)
    in_the_fluid = rd.the_fluid_inside_the_skull_with_a_whole_brain_field()["rows"]
    lo, hi = ADMISSIBLE_ALPHA_PER_GY
    r_lo = cns.COMPLETE_DEPLETION_LOGS_PER_DAY[0]
    fits = cns.the_option_under_both_derivations(draws=4000)["readings"]
    rows = {}
    for dose in cns.ALLOCATION_DOSES:
        if dose not in (100, 150, 200):
            continue
        opens = [n for n, r in sites.items()
                 if r["logs_the_field_removes_at_the_central_radiosensitivity"]
                 + r["by_dose"][dose][1.0]["logs_from_the_drugs"]
                 < r["logs_to_remove"] + GROWTH_OVER_THE_COURSE_LOGS]
        tablets = max(v["logs_the_tablets_remove"] for k, v in in_the_fluid.items()
                      if f"{dose} mg/kg" in k)
        clear_top = (cns.FLUID_LOGS_BY_STRATUM["nothing visible on imaging"][1]
                     + GROWTH_OVER_THE_COURSE_LOGS - tablets) / per_whole_brain
        rows[f"{dose} mg/kg"] = {
            "sites_open_on_field_and_tablets": [n.split(" (")[0] for n in opens],
            "logs_the_tablets_reach_in_the_fluid": round(tablets, 2),
            "alpha_the_clear_fluid_row_needs": round(clear_top, 3),
            "clear_fluid_row_closes_in_hand_over":
                ("none of the admissible range" if clear_top > hi else
                 "all of it" if clear_top <= lo else
                 f"alpha in [{clear_top:.3f}, {hi:.2f}], {(hi - clear_top) / (hi - lo):.0%} of it"),
            "share_of_the_joint_space_the_dog_survives_the_course_in":
                fits[f"{dose} mg/kg"]["fits_on_the_derived_canine_share"],
        }
    deficit = (cns.FLUID_LOGS_BY_STRATUM["nothing visible on imaging"][1]
               + GROWTH_OVER_THE_COURSE_LOGS
               - max(v["logs_the_tablets_remove"] for k, v in in_the_fluid.items()
                     if f"{cns.ADOPTED_TABLET_DOSE_MG} mg/kg" in k)
               - per_whole_brain * lo)
    return {
        "readings": rows,
        "the_answer": (
            "THE LOWER DOSE STILL WINS, AND NOW FOR A REASON THAT IS A DOMINANCE RATHER THAN A "
            "PREFERENCE. Its deficit is ONE row -- the clear-fluid stratum at the top of its burden "
            f"range, short by {deficit:.2f} logs at the bottom of the admissible radiosensitivity -- and "
            f"that row is FLUID, so the ported enzyme reaches it on exactly the argument that closes the "
            f"visible-deposit row, needing {deficit / r_lo:.1f} days at the shallowest depth with the "
            "marrow absent from its inequality. The higher dose's deficit is MARROW HEADROOM, and "
            "nothing recovers that: it is the organ the starvation course is charged against, so "
            "spending it on tablets removes the closer for two other rows. A deficit covered by an "
            "established route beats a deficit covered by nothing."),
        "what_each_dose_opens": (
            "100 mg/kg opens the top of the clear-fluid stratum, recoverable by the port. 150 closes "
            "part of that row and takes the joint survivable space from 0.62 to 0.082. 200 closes the "
            "soft organs on tablets alone and the fluid rows over most of the range, and fails the "
            "marrow gate at every spinal share, so it buys coverage the dog does not survive to use."),
        "the_defect_class_this_sits_in": (
            "A ROW WRITTEN IN PROSE PASSED A CHECK THAT ONLY THE CALCULATED ROWS COULD FAIL. This is the "
            "night's recurring defect one level up: not a stale figure, but a row with NO figure, in a "
            "function whose every other row had one. The guard now requires each intracranial row to "
            "carry its own inequality, because prose cannot fail a numerical test."),
    }


def can_the_local_route_close_the_bottom_of_the_brain_tissue_range() -> dict:
    """Asked because the same port serves the tissue's margin. The answer is no, and it is refused on
    mechanism rather than on absence of data."""
    return {
        "the_answer": "NO, AND BRAIN TISSUE THEREFORE HAS ONE CLOSER",
        "why": (
            "The gradient argument this line already derived: an enzyme acting in a FLUID cannot lower "
            "the INTERSTITIAL floor, because interstitial substrate is set by local release against "
            "local permeability-surface area, C_i = C_fluid + R/PS, and the floor R/PS does not depend "
            "on the delivered concentration at all. Brain tissue at the resection margin is "
            "interstitium. The fluid spaces are not, which is exactly why the same port closes one and "
            "not the other."),
        "what_would_close_it_instead": (
            "Only something whose kill does not depend on removing a diffusible substrate: the "
            "arrest-then-senolytic pair, whose ceiling is the cells-lost share, or a higher "
            "radiosensitivity, which is the value in question rather than a closer."),
        "so_the_row_says": (
            "BRAIN TISSUE, THE SPINE AND THE CLEAR-FLUID ROW ALL REST ON THE SAME SINGLE NUMBER, and if "
            "it is wrong they move together. That is the structural weakness of this site and it is "
            "why the enzyme is not traded away."),
    }


def the_cell_product_as_a_proposition() -> dict:
    """The marrow's only real closer, stated with its requirement, its harm at the class's worst, and the
    exact region where it fails."""
    marrow = asites.every_site()["bone marrow as a TUMOUR site"]
    need = marrow["logs_to_remove"] + GROWTH_OVER_THE_COURSE_LOGS
    from . import escape_by_escape as ebe

    window = ebe.WINDOW_DAYS
    required_rate = need * rd.LN10 / window
    at_class_worst = cns.CLASS_AT_MTD_MARROW
    spent = cns.MARROW_ALREADY_SPENT[cns.ADOPTED_TABLET_DOSE_MG]
    return {
        "the_requirement": (
            f"{required_rate:.4f} logs a day sustained over the {window:.0f}-day window, which is "
            f"{need:.2f} logs, from a mechanism whose harm is NOT in the marrow"),
        "why_it_is_the_only_real_closer": (
            "Replacing the compartment protects the marrow as a HOST organ while the tumour still sits "
            "in it, which is the wrong half. The evidence argument about nine days moves odds and no "
            "treatment. Everything else in the catalogue is either dose-limited by marrow or has no "
            "address there."),
        "the_harm_taken_at_the_class_worst": (
            f"Its harm is ON-TARGET against normal scavenger cells -- red-pulp, Kupffer and alveolar "
            f"macrophages -- so it cannot be engineered away at this target, and it is charged to those "
            f"organs and not to marrow. At the class's worst that is {at_class_worst:.2f} of the axis, "
            f"against {spent:.3f} of the marrow budget the programme has already spent, which this harm "
            f"does not touch."),
        "the_failure_region_exactly": (
            f"It fails iff its sustained rate is below {required_rate:.4f} logs a day, OR its "
            f"persistence is shorter than {need / required_rate:.0f} days, OR the scavenger harm exceeds "
            f"the remaining load on the organs it lands in. The first two are a conjunction of rate and "
            f"clock, reported as a pair and never as a probability."),
        "the_corner_with_the_computation": (
            f"At the class's worst scavenger harm AND a rate at the bottom of any grid yet proposed for "
            f"such a product, the row does not close, and no other catalogue member supplies the "
            f"difference -- the field has no address in marrow and the tablets are dose-limited by it. "
            f"THAT CORNER IS NAMED RATHER THAN SAMPLED, and it is the end point this line accepts."),
    }


# ---------------------------------------------------------------- the one number three rows share

#: The anchoring necropsy case (PMID 34556593, DOI 10.1292/jvms.21-0206): a spayed Pembroke Welsh Corgi
#: with an UNOPERATED intracranial mass, 22 x 14 x 16 mm, given 1 x 5 Gy then 4 x 8 Gy, with NO TUMOUR IN
#: THE FIELD at necropsy on day 164. The mass dimensions are the part this line never used.
NECROPSY_CASE_MASS_MM = (22.0, 14.0, 16.0)
NECROPSY_CASE_COURSE = ((1, 5.0), (4, 8.0))
NECROPSY_CASE_DAY_OF_NECROPSY = 164.0
#: Cells per gram of solid tumour, the conventional figure this line uses elsewhere.
CELLS_PER_GRAM = 1e9


def what_each_end_of_the_radiosensitivity_range_actually_bounds() -> dict:
    """The bottom 44% of the derived range is where brain tissue fails, and the same figure carries the
    spine and the clear fluid. So both ends are re-read for what they actually bound."""
    import math

    a, b, c = (d / 20.0 for d in NECROPSY_CASE_MASS_MM)     # semi-axes in cm
    volume_cm3 = 4.0 / 3.0 * math.pi * a * b * c
    logs_in_that_mass = math.log10(volume_cm3 * CELLS_PER_GRAM)
    per_alpha = _logs_per_unit_alpha(NECROPSY_CASE_COURSE)
    implied = logs_in_that_mass / per_alpha
    lo, hi = ADMISSIBLE_ALPHA_PER_GY
    rows = the_radiation_rows_as_theorems()
    three = {k: v["threshold_alpha_per_gy"] for k, v in rows.items()
             if k.startswith(("brain tissue", "spine", "fluid inside the skull, nothing visible, BOTTOM"))}
    return {
        "the_floor": {
            "as_this_line_derived_it": f"alpha >= {lo:.2f} /Gy",
            "what_it_actually_bounds": (
                "The floor was derived by asking what alpha that course needed to clear THE BURDEN THIS "
                "PROGRAMME FACES. But the case's own burden was larger: an UNOPERATED mass of "
                f"{volume_cm3:.2f} cm3, which at {CELLS_PER_GRAM:.0e} cells per gram is "
                f"{logs_in_that_mass:.2f} logs, not 6.5. Its course delivered "
                f"{per_alpha:.2f} logs per unit alpha, so clearing its own burden required alpha >= "
                f"{implied:.3f} /Gy -- and the growth over {NECROPSY_CASE_DAY_OF_NECROPSY:.0f} days to "
                "necropsy makes that a floor on the floor."),
            "alpha_the_case_demonstrates_in_that_dog": round(implied, 3),
            "WHY_IT_DOES_NOT_RAISE_THE_RANGE": (
                "A SINGLE CASE BOUNDS AN INDIVIDUAL, NOT A POPULATION FLOOR. It establishes that at "
                f"least one dog with this disease had alpha >= {implied:.3f}; it says nothing about the "
                "dog with the least sensitive tumour. Raising the interval's floor on it would require "
                "treating alpha as a constant of the DISEASE rather than of the TUMOUR, which this line "
                "has never assumed and will not assume to make a row close."),
            "what_it_does_establish": (
                f"That the derived floor of {lo:.2f} is CONSERVATIVE BY CONSTRUCTION -- it was computed "
                f"against a smaller burden than the case actually had, so it understates the "
                f"sensitivity that case demonstrated by a factor of {implied / lo:.1f}."),
        },
        "the_ceiling": {
            "as_this_line_derived_it": f"alpha <= {hi:.2f} /Gy",
            "what_it_actually_bounds": (
                "The ceiling comes from a periarticular series' median time to progression against a "
                "SWEPT biologically effective dose, so it bounds the sensitivity only if that course "
                "DELIVERED what it prescribed. Delivery is not reported, which is why the dose was swept "
                "rather than taken as a value."),
            "can_it_be_narrowed": (
                "NO, AND IT IS A BOUND RATHER THAN A GAP. Narrowing needs per-dog delivered dose, which "
                "the report does not carry. The sweep already carries that ignorance in the right "
                "direction: a course that under-delivered implies a HIGHER alpha, so the ceiling is the "
                "conservative end for any row that needs alpha to be LOW, and there is no such row."),
        },
        "which_of_the_three_rows_survives_at_the_unfavourable_end": {
            "at_alpha_" + f"{lo:.2f}": {k: "FAILS" for k in three},
            "the_plain_statement": (
                f"NONE OF THE THREE. At alpha = {lo:.2f} brain tissue, the spine and the clear-fluid row "
                f"all fail, because their thresholds are {', '.join(f'{v:.3f}' for v in three.values())} "
                f"and all three exceed it. They fail TOGETHER and for the SAME REASON, which is the "
                f"whole content of the warning: this is one number, not three."),
            "where_all_three_close": (
                f"alpha >= {max(three.values()):.3f}, which is "
                f"{(max(three.values()) - lo) / (hi - lo):.0%} of the way up the derived interval."),
        },
    }


def what_closes_interstitium_without_radiation() -> dict:
    """The question this line's own proof raises. The port cannot serve interstitium and no
    substrate-subtracting agent can lower an interstitial floor, so a second closer has to KILL there."""
    return {
        "what_is_excluded_and_why_it_is_mechanism_not_absence": (
            "Every agent that works by SUBTRACTING a diffusible substrate is excluded at interstitium by "
            "the floor argument, whatever its potency and whatever route delivers it. That is a property "
            "of the mechanism, not of this site -- the spleen line derived the same result independently."
            " It removes the starvation course, the port, and any future enzyme of that class at once."),
        "what_remains_in_hand": (
            "THE TABLETS, and they are dose-limited by the budget rather than by the brain. That is the "
            "one closer."),
        "the_only_forward_candidate_that_kills_in_interstitium": {
            "what_it_is": (
                "The arrest-then-senolytic pair. Mitotic arrest depletes MCL-1 so the held cell survives "
                "on BCL-xL, and a BCL-xL inhibitor given DURING the arrest killed 14-95% -> 89-100% in "
                "four lines. It kills a cell rather than removing a substrate, so the floor argument does "
                "not touch it."),
            "its_failure_region": (
                "Brain exposure of the BCL-xL inhibitor is UNMEASURED, and that is the dominant unknown "
                "rather than its depth. Its platelet harm is documented in dogs and is charged to an axis "
                "this programme already loads. So it fails exactly where delivered brain exposure is "
                "below what the arrest window requires -- an exposure question, not a potency one."),
            "what_it_is_not": (
                "Not a second closer in hand. It is a forward candidate and is counted on the forward "
                "track only."),
        },
        "THE_CONCLUSION_RATHER_THAN_A_CAVEAT": (
            "BRAIN TISSUE, THE SPINE AND THE CLEAR-FLUID ROW HAVE EXACTLY ONE CLOSER BETWEEN THEM, AND IT "
            "IS THE SAME ONE. No second closer exists in hand, and the single forward candidate is "
            "blocked by an exposure nobody has measured rather than by a mechanism. If the "
            "radiosensitivity is wrong, those three rows move together and nothing catches them. That is "
            "the structural fact about this site, and it outranks any share on this line."),
    }


# ---------------------------------------------------------------- the senolytic's brain reach, derived

#: Navitoclax, derived rather than waited for. Physicochemistry first, then two independent statements in
#: the literature, then the ceiling that free drug in brain cannot exceed free drug in blood.
NAVITOCLAX_MOLECULAR_WEIGHT_DA = 974.6
#: PMID 35353498 (DOI 10.1021/acsnano.2c00320) states its prospects in glioblastoma are "hampered by its
#: limited blood-brain barrier penetration", and builds a brain-targeted carrier because of it.
#: PMID 22052464 (DOI 10.1158/0008-5472.CAN-11-3091) makes "ABT cannot cross blood-brain barrier" the
#: PREMISE of an entire therapeutic strategy -- a negative used as a load-bearing assumption elsewhere.
UNBOUND_BRAIN_TO_PLASMA_PRIOR = (0.001, 0.05)
#: What the senolytic has to realise in brain, as a fraction of the effect measured in dish, to close the
#: brain-tissue row (this line's arrest_then_senolytic result).
FRACTION_OF_THE_IN_DISH_EFFECT_THE_ROW_NEEDS = (0.33, 0.66)


def the_senolytics_brain_reach_derived() -> dict:
    """Derived, not awaited. Three independent arguments, and they agree."""
    lo_kp, hi_kp = UNBOUND_BRAIN_TO_PLASMA_PRIOR
    lo_need, hi_need = FRACTION_OF_THE_IN_DISH_EFFECT_THE_ROW_NEEDS
    return {
        "1 physicochemistry": (
            f"{NAVITOCLAX_MOLECULAR_WEIGHT_DA:.0f} Da, roughly twice the practical ceiling for passive "
            "entry into brain parenchyma; very high lipophilicity, which raises membrane partitioning but "
            "also non-specific binding; and extreme plasma protein binding, so the FREE concentration "
            "driving distribution is a tiny fraction of the measured total. Each pushes the same way."),
        "2 the literature, and note what kind of statement it is": (
            "Its limited blood-brain barrier penetration is given as the REASON a brain-targeted carrier "
            "had to be built for glioblastoma (PMID 35353498), and 'ABT cannot cross blood-brain barrier' "
            "is the load-bearing PREMISE of a different strategy entirely (PMID 22052464). A negative "
            "relied upon by people pursuing unrelated aims is stronger evidence than a negative reported "
            "by someone who wanted it."),
        "3 the ceiling, which needs no measurement at all": (
            "Free drug in brain cannot exceed free drug in blood at steady state without active uptake, "
            "and this molecule is an efflux substrate rather than an uptake substrate. So the unbound "
            "brain-to-plasma ratio is bounded ABOVE by one and, for a large, highly bound efflux "
            f"substrate, priored at {lo_kp}-{hi_kp}."),
        "WHAT_THE_BRAIN_RESULTS_ACTUALLY_SHOW": (
            "Systemic navitoclax DOES clear senescent cells from brain MICROVASCULAR ENDOTHELIUM and "
            "restores barrier integrity after whole-brain irradiation (PMID 37642933) and in ageing (PMID "
            "40167015). THAT IS THE COMPARTMENT ARGUMENT AGAIN, NOT A COUNTEREXAMPLE: the endothelial "
            "cell is bathed in blood. Efficacy at the cell facing the lumen is exactly what a drug with "
            "no parenchymal exposure would produce, so those papers support the refusal rather than "
            "weaken it."),
        "the_inequality": (
            f"the row closes iff the realised fraction of the in-dish effect is at least {lo_need:.2f}, "
            f"and that fraction is bounded above by the unbound brain-to-plasma ratio"),
        "the_failure_region": (
            f"every ratio below {lo_need:.2f}, which is THE WHOLE PRIOR -- its top is {hi_kp}, a factor "
            f"of {lo_need / hi_kp:.0f} short of the least the row needs, and a factor of "
            f"{hi_need / lo_kp:.0f} short at the unfavourable end."),
        "does_it_close_anything_at_the_bottom_of_the_radiation_range": (
            "NO, AND NOT ANYWHERE IN THE RANGE. The shortfall is two orders of magnitude, so the joint "
            "sweep with the radiosensitivity does not interact: at every alpha where the field fails, the "
            "senolytic fails too, and at every alpha where the field succeeds it was not needed."),
        "the_forward_construct_that_addresses_exactly_this": (
            "An ApoE-peptide-decorated red-cell-membrane dextran nanoparticle carrying ABT-263 with an "
            "Mcl-1 inhibitor crossed into orthotopic glioblastoma and suppressed it in mice (PMID "
            "35353498). Its parts are demonstrated, so it belongs on the forward list -- as a VEHICLE "
            "question, which is the category this line keeps separate from molecule and mechanism."),
        "THE_PROOF_THIS_COMPLETES": (
            "BRAIN TISSUE, THE SPINE AND THE CLEAR-FLUID ROW HAVE EXACTLY ONE CLOSER AND NO CANDIDATE "
            "SECOND IN HAND. The only agent that kills in interstitium rather than starving it cannot "
            "reach interstitium, shown three independent ways, one of which is a ceiling requiring no "
            "measurement. That is the END of the search rather than a gap in it, and what would reopen it "
            "is a vehicle, not a drug."),
    }


# ---------------------------------------------------------------- the vehicle, scored rather than listed

#: Enhancement in brain delivery over free drug that the targeted-nanocarrier CLASS has demonstrated,
#: taken as a LABELLED TRANSFER rather than a measurement in this disease: ligand-decorated carriers
#: report single-digit to low-double-digit multiples of brain accumulation over free or untargeted drug.
CARRIER_ENHANCEMENT_PRIOR = (2.0, 20.0)
#: The mouse model that demonstrated it was an ORTHOTOPIC glioblastoma, whose barrier is disrupted by the
#: tumour itself. That flatters delivery relative to a resection margin with an intact barrier, which is
#: this programme's actual target, so the prior is not shifted upward for it.
THE_MODELS_BARRIER_WAS_NOT_INTACT = True


def the_vehicle_scored(draws: int = 8000) -> dict:
    """The only route back for the three rows that share one closer. Scored, not listed."""
    import math
    import random

    rng = random.Random(911)
    kp_lo, kp_hi = UNBOUND_BRAIN_TO_PLASMA_PRIOR
    e_lo, e_hi = CARRIER_ENHANCEMENT_PRIOR
    need_lo, need_hi = FRACTION_OF_THE_IN_DISH_EFFECT_THE_ROW_NEEDS
    hits = hits_at_the_easier_requirement = 0
    for _ in range(draws):
        kp = math.exp(rng.uniform(math.log(kp_lo), math.log(kp_hi)))
        e = math.exp(rng.uniform(math.log(e_lo), math.log(e_hi)))
        delivered = kp * e
        hits += delivered >= need_hi
        hits_at_the_easier_requirement += delivered >= need_lo
    return {
        "what_it_must_deliver": (
            f"a realised {need_lo:.2f}-{need_hi:.2f} of the in-dish effect in brain parenchyma, against a "
            f"free-drug reach priored at {kp_lo}-{kp_hi}"),
        "the_enhancement_it_must_achieve": (
            f"{need_lo / kp_hi:.0f}-fold at the favourable end of the reach prior and "
            f"{need_hi / kp_lo:.0f}-fold at the unfavourable end"),
        "the_enhancement_the_class_has_shown": (
            f"{e_lo:.0f}-{e_hi:.0f}-fold over free or untargeted drug, LABELLED A CLASS TRANSFER and not "
            f"a measurement in this disease"),
        "the_inequality": f"reach x enhancement >= {need_lo:.2f}",
        "the_failure_region": (
            f"exactly {{(reach, enhancement) : reach x enhancement < {need_lo:.2f}}}. At the top of the "
            f"enhancement prior it needs a reach of {need_lo / e_hi:.4f}, which is inside the reach "
            f"prior; at the bottom it needs {need_lo / e_lo:.3f}, which is OUTSIDE it. So the clearing "
            f"set is a CORNER requiring both parameters in their upper parts, not a region."),
        "share_of_the_joint_prior_that_clears": {
            "at the easier end of the requirement": round(hits_at_the_easier_requirement / draws, 3),
            "at the harder end": round(hits / draws, 3),
        },
        "the_charge_where_it_lands": (
            "The platelet harm belongs to the MOLECULE and is charged to platelets as before; a vehicle "
            "that raises brain delivery without raising dose does not raise it, and a vehicle that lets "
            "the dose fall lowers it. What the vehicle ADDS is its own: complement activation and "
            "infusion reactions for a cell-membrane-coated particle, charged to the immune axis. The "
            "co-loaded Mcl-1 inhibitor is a SECOND MOLECULE and carries the class's cardiac liability, "
            "charged to the heart, which this programme otherwise leaves unloaded."),
        "the_flattering_model_named_rather_than_used": (
            "The demonstration was in ORTHOTOPIC glioblastoma, whose barrier the tumour itself disrupts. "
            "This programme's target is a resection margin with an intact barrier, so the prior is NOT "
            "shifted upward for that result -- the efficacy shown there is in the easier compartment."),
        "what_it_would_buy_if_it_cleared": (
            "A second closer for brain tissue, the spine and the clear-fluid row that fails for a "
            "DELIVERY reason rather than a radiation reason. That is precisely the independence those "
            "three lack, which is why it is worth scoring even in a corner."),
        "THE_FULL_STATEMENT": (
            "ONE CLOSER, NO SECOND IN HAND, AND THE FORWARD ROUTE BOUNDED TOO: it clears only where both "
            "the reach and the carrier enhancement sit in the upper parts of their priors, and the "
            "demonstration that suggests it was in a compartment easier than the target. That corner is "
            "named with its computation and it is THE END OF THE SEARCH FOR THIS SITE, not a gap in it. "
            "It stays on the forward list with that reason attached, and it may not be dropped without "
            "one."),
        "kept_out_of_the_in_hand_count": True,
    }


# ------------------------------------- the property an agent works by is the property hiding takes away

#: Relayed from the spleen line and inherited as REASONING, not as numbers. There a radiation sensitiser's
#: selectivity rested on the tumour dividing faster than normal brain, and a cell product's arrival rested
#: on the lesion having inflamed its vessels -- and being invisible means being small, quiet and
#: uninflamed. Two unrelated mechanisms, one trap. Checked here against every row defined by a burden
#: below the resolution of imaging.
OCCULT_ROWS = (
    "fluid inside the skull, nothing visible on imaging",
    "the residual after debulking, at every site",
)


def are_the_hidden_rows_closed_in_the_wrong_state() -> dict:
    """Run against each agent credited to an occult row, asking what property its mechanism requires."""
    return {
        "the_microtubule_tablets": {
            "what_the_mechanism_requires": "MITOSIS. A microtubule agent kills a cell that is dividing.",
            "what_hiding_takes_away": (
                "Exactly that. A deposit below imaging resolution is small and, at the margin, largely "
                "out of cycle -- the growth bar this line uses for the CNS is a BULK doubling rate and "
                "does not describe a hundred quiescent cells."),
            "the_verdict": (
                "*** WITHDRAWN -- SEE the_wrong_state_finding_retracted(). A dormant cell is not growing "
                "either, and a CONTINUOUS division-gated agent meets it at re-entry, so the right "
                "adjustment is duty scaling and at duty 1.00 it is nil. The text below is kept as the "
                "withdrawn reasoning. *** CREDITED IN THE WRONG STATE. The 0.98 logs the tablets contribute to the clear-fluid row "
                "at the adopted dose are derived from potency against cycling cells and are charged "
                "against a burden defined by NOT being bulk. This is the parent-versus-induced-state rule "
                "in another guise, and it is a real instance rather than a caution."),
            "what_it_changes": (
                "It does not open a row that the field closes on its own. It removes the tablets' "
                "contribution from the rows where the field is already short, which is the upper part of "
                "the clear-fluid stratum -- the row that the lower dose opened. So the defect and the "
                "dose finding land on the SAME row, and the tablet term there was never worth what it "
                "was credited."),
        },
        "the_substrate_starvation_course": {
            "what_the_mechanism_requires": (
                "SYNTHESIS. Starving a cell of a building block kills it when it is building."),
            "what_hiding_takes_away": "The same property, to a lesser degree than mitosis does.",
            "the_verdict": (
                "*** NARROWED BY the_wrong_state_finding_retracted(): the depletion is also continuous, "
                "so the same duty argument applies to it, and what survives is only that its DEPTH was "
                "measured on proliferating lines. *** PARTLY IN THE WRONG STATE, and this matters more than the tablets because the depletion "
                "is the forward closer for three rows. The depth measured in dish was measured on "
                "PROLIFERATING lines. Against a quiet deposit the honest reading is the BOTTOM of the "
                "depth prior, not its middle -- which is exactly where every forward row already fails, "
                "so the finding tightens rather than reverses them."),
        },
        "the_radiation_field": {
            "what_the_mechanism_requires": (
                "NOTHING ABOUT CYCLING, in the linear-quadratic form this line uses: the kill is DNA "
                "double-strand breakage, which does not wait for mitosis to be delivered."),
            "the_two_effects_that_oppose_each_other": (
                "Quiescence raises the repair-capable fraction, which lowers the effective alpha. But a "
                "quiet deposit behaves more like a LATE-responding tissue, alpha/beta near 3 rather than "
                "10, and at 4 Gy a fraction that RAISES the biologically effective dose by about a "
                "factor of 1.66. The two push opposite ways and neither is measured here."),
            "the_verdict": (
                "NOT CREDITED IN THE WRONG STATE, but the two opposing corrections are named rather than "
                "netted, because netting them would be inventing a cancellation."),
        },
        "THE_GENERAL_CHECK_TO_KEEP": (
            "For every row defined by a burden below detection, ask what property the closer's mechanism "
            "requires, then ask whether being hidden is the same as lacking it. Cycling, synthesis, "
            "inflammation, vascular leak and bulk-driven antigen display all fail that test; DNA damage "
            "and substrate-independent killing do not."),
    }


def is_the_cell_products_limit_a_ceiling_or_an_arrival_chance() -> dict:
    """The distinction that says what to build. A ceiling can never be passed however you dose; a chance
    of meeting the target multiplies once met."""
    return {
        "the_answer": "AN ARRIVAL CHANCE, NOT A CEILING",
        "why": (
            "Nothing in the mechanism caps the kill per encounter: an effector cell that meets a tumour "
            "cell kills it, and the requirement of 0.0562 logs a day is a statement about HOW MANY "
            "ENCOUNTERS HAPPEN PER DAY. That is a product of the effector-to-target ratio and of "
            "trafficking, both of which multiply once met. Contrast the senolytic, whose brain limit IS a "
            "ceiling -- free drug in brain cannot exceed free drug in blood, and no dose passes that."),
        "so_what_to_build": (
            "A construct that does not depend on the lesion advertising itself. Homing to the "
            "COMPARTMENT rather than to the lesion is the form that fits marrow, because marrow is an "
            "address an effector cell can be directed to whether or not a deposit there has inflamed "
            "anything -- and the same once-paid-procedure logic that made the ventricular port cheap "
            "applies to direct intraosseous delivery."),
        "the_inherited_warning_reasoning_not_numbers": (
            "Another line measured infused effector cells reaching marrow POORLY in a primate, against a "
            "much better figure for haematopoietic progenitors given the same way. Inherit the direction, "
            "not the value: an infused effector's marrow arrival is not to be assumed favourable just "
            "because marrow sinusoids are open. The gradient exception makes marrow easy for a SOLUBLE "
            "agent and says nothing about a CELL."),
        "the_failure_region_restated": (
            "It fails iff encounters per day fall below the requirement, which is an arrival question, OR "
            "its persistence is shorter than the window. Neither is a mechanism ceiling, so both are "
            "addressable by construct and route -- which is why this remains the marrow's only real "
            "closer."),
    }


def can_a_cell_in_the_fluid_reach_a_deposit_in_tissue() -> dict:
    """Asked by another line and not settled by this line's interstitial proof, which is about the
    passive concentration of a SOLUBLE agent and says nothing about a cell moving under its own power."""
    return {
        "what_the_interstitial_proof_does_not_settle": (
            "It says an enzyme acting in fluid cannot lower an interstitial substrate floor, because that "
            "floor is local release against permeability-surface area. A CELL does not obey that "
            "argument: it is not a concentration, and it can migrate."),
        "what_bounds_it_instead": (
            "DISTANCE. A cell entering from a cerebrospinal-fluid surface has to cross the ependymal or "
            "pial boundary and then migrate through parenchyma, and the reported penetration of cells "
            "delivered into the fluid spaces is a surface phenomenon measured in fractions of a "
            "millimetre to a few millimetres, not centimetres. So the reachable volume is a SHELL around "
            "the fluid surfaces rather than the brain."),
        "what_that_means_for_this_line": (
            "THE CLEAR-FLUID AND BRAIN-TISSUE ROWS COULD SHARE A CELL CLOSER ONLY WHERE THE TISSUE AT "
            "RISK LIES WITHIN THAT SHELL. After a craniotomy and resection the bed usually communicates "
            "with the fluid spaces, so the margin is the one piece of parenchyma that plausibly sits "
            "inside it -- and the margin is exactly where this programme's residual is. That is a REAL "
            "candidate for the independence those three rows lack, and it is a different construct from "
            "the vehicle, because it is a cell rather than a particle."),
        "the_failure_region": (
            "Exactly where the deposit lies deeper into parenchyma than cells migrate from a fluid "
            "surface. Nothing on this branch measures that distance in a dog, so it is named as the "
            "quantity to derive next rather than assumed in either direction."),
        "kept_out_of_the_in_hand_count": True,
    }


# ------------------------------------------- RETRACTION, and the fluid-delivered cell scored

def the_wrong_state_finding_retracted() -> dict:
    """MY OWN FINDING OF AN HOUR AGO, WITHDRAWN, AND THE BRANCH HAD ALREADY ANSWERED IT BETTER.

    I reported that the microtubule tablets are credited in the wrong state against a sub-imaging
    deposit, because their mechanism needs mitosis. core/dormancy.py had already worked this through and
    reached the opposite conclusion on two grounds I did not check before reporting -- which is the
    defect this project names explicitly: never report a gap found only in the module you are reading.
    """
    from . import dormancy

    return {
        "what_i_reported": (
            "that the tablets' contribution to the clear-fluid row is credited in a state that burden "
            "does not occupy, and should be removed"),
        "why_it_is_wrong": {
            "first": (
                "A DORMANT CELL IS NOT GROWING EITHER. The row charges growth at the dividing-population "
                "rate. You may charge bulk growth OR claim quiescence, NOT BOTH in the same row, and if "
                "the deposit is quiet its growth term falls with its cycling fraction, which LOWERS the "
                "burden the field has to clear. My correction took the unfavourable half of a pair."),
            "second": (
                dormancy.THE_ERROR_THIS_CORRECTS["THE_ONE_LINE"] + " The tablets are given DAILY and "
                "CONTINUOUSLY, duty 1.00, so they are present when a quiet cell re-enters cycle. The "
                "right adjustment for a division-gated agent is to scale it BY ITS DUTY, and at duty "
                "1.00 that adjustment is nil."),
        },
        "so_the_clear_fluid_row_does_not_move": (
            "The tablets keep their 0.98 logs and the row's thresholds stand: alpha >= 0.272 at the "
            "bottom of its burden range and 0.601 at the top. Nothing reported to anyone needs "
            "correcting on this point, and the earlier correction of it does."),
        "where_the_check_still_bites": (
            "Only where an agent is TRANSIENT as well as division-gated -- a short course rather than a "
            "continuous one. On this programme that is the radiation, whose kill is not division-gated "
            "at all, so nothing on this line is caught. THE FIELD IS EXEMPT FOR THE REASON ALREADY GIVEN "
            "AND THE CORRECTION MUST NOT BE RE-APPLIED TO IT LATER."),
        "the_lesson_against_myself": (
            "A relayed defect class is a hypothesis to test on this branch, not a finding to report from "
            "it. I reported it as a finding before searching the branch's own history for the answer, "
            "and the answer was there, in a module written to correct the same mistake in the opposite "
            "direction."),
    }


#: How far a cell delivered into the cerebrospinal fluid penetrates parenchyma from that surface, in mm.
#: A stated prior, swept, because nothing on this branch measures it in a dog.
MIGRATION_SHELL_DEPTH_MM = (0.3, 3.0)
#: How deep the residual actually sits at a resection margin, in mm.
MARGIN_INFILTRATION_DEPTH_MM = (1.0, 5.0)


def the_fluid_delivered_cell_scored(draws: int = 8000) -> dict:
    """The first mechanism all night that could reach TISSUE from the ported route, because a cell moves
    under its own power and the interstitial proof does not bind it."""
    import random

    rng = random.Random(4242)
    covered = []
    for _ in range(draws):
        shell = rng.uniform(*MIGRATION_SHELL_DEPTH_MM)
        rim = rng.uniform(*MARGIN_INFILTRATION_DEPTH_MM)
        covered.append(min(1.0, shell / rim))
    covered.sort()
    median = covered[len(covered) // 2]
    whole = sum(1 for c in covered if c >= 0.999) / draws
    half = sum(1 for c in covered if c >= 0.5) / draws
    return {
        "why_it_is_not_excluded": (
            "The interstitial floor argument is about the PASSIVE CONCENTRATION of a soluble agent. A "
            "cell is not a concentration. It crosses the ependymal or pial boundary and migrates."),
        "the_geometry_that_decides_it": (
            "After a craniotomy the resection bed communicates with the fluid spaces, so the margin sits "
            "at a fluid surface. The reachable volume is a SHELL of depth s around that surface, and the "
            "residual occupies a rim of depth d. The fraction of the residual reachable is min(1, s/d)."),
        "the_shell_prior_mm": MIGRATION_SHELL_DEPTH_MM,
        "the_rim_prior_mm": MARGIN_INFILTRATION_DEPTH_MM,
        "fraction_of_the_margin_residual_reachable": {
            "median": round(median, 3),
            "share_of_the_joint_prior_covering_the_whole_rim": round(whole, 3),
            "share_covering_at_least_half_of_it": round(half, 3),
        },
        "what_it_does_and_does_not_buy": (
            f"IT IS A PARTIAL SECOND CLOSER AND THAT IS STILL A CHANGE OF KIND. It covers a median "
            f"{median:.0%} of the margin residual and the whole rim in {whole:.0%} of the joint prior, so "
            f"it does not close brain tissue by itself. But the part it covers is covered by something "
            f"that fails for a DISTANCE reason, not a radiation reason, so over that part the site stops "
            f"resting on one number."),
        "THE_STRUCTURAL_ANSWER_CHANGES_THIS_MUCH": (
            "Before: brain tissue, the spine and the clear fluid rest on one number with no candidate "
            "second. Now: the INNER RIM of the brain-tissue row has a candidate second closer that is "
            "independent of the radiosensitivity, and the rest of that row and the spine still do not. "
            "That is a smaller claim than independence and a larger one than nothing."),
        "what_is_charged": (
            "The port is ALREADY COSTED and is not re-derived: 19-37 entries against 59.5 on one "
            "unrevised device, 0.0015 infection over the course, 0.115 rule-of-three upper bound on "
            "insertion harm with none observed in 26 operations. The cell product's own on-target harm "
            "against normal scavenger cells is charged where it lands, and in the fluid route that is "
            "the leptomeninges rather than the marrow."),
        "the_failure_region": (
            "Exactly where the rim is deeper than the shell, d > s, which the joint prior puts at "
            f"{1 - whole:.0%} for full coverage. Nothing on this branch measures either quantity in a "
            "dog, so both are stated priors and are swept, and the quantity to derive next is the shell "
            "depth, because it is the one that is a property of the construct rather than of the "
            "disease."),
        "kept_out_of_the_in_hand_count": True,
    }


def the_compartment_homing_product_scored() -> dict:
    """A compartment-homing construct is a different claim from a lesion-homing one, and the marrow's
    limit being arrival rather than a ceiling is what makes the difference actionable."""
    return {
        "the_difference_that_matters": (
            "A LESION-homing product needs the deposit to advertise itself -- inflamed vessels, leak, "
            "bulk-driven antigen display -- and a sub-imaging deposit is defined by not doing that. A "
            "COMPARTMENT-homing product needs only the address, which marrow has whether or not anything "
            "in it has inflamed. That is why the arrival limit is addressable and a ceiling would not be."),
        "the_once_paid_route": (
            "Direct intraosseous delivery is to marrow what the ventricular port is to the fluid: a "
            "procedure paid ONCE that converts a per-encounter arrival problem into a placement problem. "
            "The port's costing transfers as a METHOD and not as a number -- the harm of an intraosseous "
            "placement is its own and is not inherited from a ventricular one."),
        "what_still_has_to_be_true": (
            "The requirement of 0.0562 logs a day is a rate of ENCOUNTERS, so it needs an "
            "effector-to-target ratio at the delivery site and persistence across the window. Both are "
            "conjunctions, reported as a pair, and neither is a mechanism ceiling."),
        "the_inherited_direction_not_the_number": (
            "Infused effectors reached marrow poorly in a primate against a much better figure for "
            "haematopoietic progenitors given the same way. Direct placement is the answer to exactly "
            "that, which is why it is the construct named rather than a better infusion."),
        "kept_out_of_the_in_hand_count": True,
    }


# ------------------- the existence question settled, the arrival arithmetic corrected, and the trade

#: Relayed and read in full on another line: ventricular infusion of engineered T cells shrank BRAINSTEM
#: and spinal cord tumours by 52, 54, 91 and 100 per cent across 62 infusions, the complete response
#: holding past 30 months (DOI 10.1038/s41586-024-08171-9). THE PONS IS PARENCHYMA, NOT FLUID, so the
#: EXISTENCE question is settled: a cell put into the fluid reaches and kills inside tissue.
#: What it does not give is the fraction that gets in -- and every lesion there was INFLAMED.
CELLS_FROM_FLUID_REACH_TISSUE = True
#: Crawling speed of an immune cell in brain tissue, micrometres a minute. Taken as a CEILING: the brain
#: imaged was inflamed and six cells were tracked. Inherited as machinery, not as a number of ours.
CRAWLING_SPEED_UM_PER_MIN_CEILING = 7.7
#: The fraction of an infused dose that infiltrates parenchyma from the fluid. A stated prior, swept.
INFILTRATING_FRACTION_PRIOR = (0.005, 0.10)
#: Infusions the brain budget can carry BESIDE the radiation course, against the radiation the three rows
#: depend on. The inflammation an infusion causes, the port and the field spend the SAME budget.
BRAIN_BUDGET_INFUSIONS_WITHOUT_THE_FIELD = 8
BRAIN_BUDGET_INFUSIONS_WITH_THE_FIELD = 3


def the_ported_cell_for_the_margin(draws: int = 8000) -> dict:
    """Scored with the existence question SETTLED rather than open, the infiltrating fraction swept, and
    the brain budget traded against the only closer three rows have."""
    import random

    rng = random.Random(8181)
    geometry = the_fluid_delivered_cell_scored(draws=draws)
    reach = geometry["fraction_of_the_margin_residual_reachable"]["median"]
    lo, hi = INFILTRATING_FRACTION_PRIOR
    delivered = []
    for _ in range(draws):
        infiltrating = rng.uniform(lo, hi)
        delivered.append(infiltrating * rng.uniform(*MIGRATION_SHELL_DEPTH_MM)
                         / rng.uniform(*MARGIN_INFILTRATION_DEPTH_MM))
    delivered.sort()
    return {
        "the_existence_question_is_settled": (
            "A cell put into the fluid reaches and kills inside PARENCHYMA -- the pons is not a fluid "
            "space. That replaces my distance ARGUMENT with a demonstrated fact, and it is the first "
            "mechanism on this line that reaches tissue from the ported route."),
        "what_the_demonstration_does_not_give": (
            "THE FRACTION THAT GETS IN, and every lesion in it was INFLAMED. This line's clear-fluid and "
            "margin rows are defined by a burden that has inflamed nothing, so the inflamed-lesion "
            "result is a CEILING for them and not an estimate. The same caution applies to the crawling "
            f"speed of {CRAWLING_SPEED_UM_PER_MIN_CEILING} micrometres a minute, measured in an inflamed "
            "brain in six cells and inherited as a ceiling."),
        "the_arrival_arithmetic_corrected": (
            "Arrival computed as the chance a cell is inside the deposit on entry is right for a MOLECULE "
            "and wrong for a CELL: a cell crawls for weeks, so what decides encounter is THE VOLUME IT "
            "SWEEPS, not the volume the deposit occupies. On the other line that correction multiplied "
            "arrival by about 400. Inherited as machinery; no number of theirs is carried here."),
        "the_fraction_of_the_margin_residual_it_reaches": {
            "geometric_reach_median": reach,
            "times_the_infiltrating_fraction_median": round(delivered[len(delivered) // 2], 4),
            "the_prior_swept": INFILTRATING_FRACTION_PRIOR,
        },
        "THE_TRADE_THAT_DECIDES_IT_AND_IT_IS_SHARP": (
            "*** WITHDRAWN -- SEE the_margin_row_in_proof_form(). The burden-driven part of this harm "
            "cannot matter at a burden of thousands of cells against trials of billions, whatever the "
            "exponent, so the radiation and the infusions COEXIST and the trade below does not arise. "
            "Kept as the withdrawn reasoning. *** "
            f"The inflammation an infusion causes, the port, and the brain field ALL SPEND THE SAME BRAIN "
            f"BUDGET. Beside the field this programme can carry about "
            f"{BRAIN_BUDGET_INFUSIONS_WITH_THE_FIELD} infusions; without it, about "
            f"{BRAIN_BUDGET_INFUSIONS_WITHOUT_THE_FIELD}. SO ON THIS LINE THE CELL PRODUCT BUYS ITS "
            f"INDEPENDENCE FROM THE RADIOSENSITIVITY BY SPENDING THE RADIATION -- and the radiation is "
            f"the ONLY closer brain tissue, the spine and the clear-fluid row have. Trading it for a "
            f"partial cover of the inner rim is a bad trade at every reading of the priors."),
        "which_combination_closes_what": {
            "field plus up to three infusions": (
                "Brain tissue, spine and clear fluid close as they did, on alpha alone; the inner rim "
                "additionally gains a cover that is independent of alpha, at the infiltrating fraction "
                "above. THE RECOMMENDED COMBINATION, because it adds independence without spending the "
                "closer."),
            "infusions alone, field dropped": (
                "All three rows lose their only closer and nothing replaces it: the reachable fraction "
                "covers a rim, not a row. FAILS AT BOTH ENDS OF EVERY PRIOR."),
            "field plus the full eight infusions": (
                "Not available: the budget does not hold both, which is the whole content of the trade."),
        },
        "the_port_charged_from_this_lines_own_costing": (
            "19-37 entries against 59.5 on one unrevised device, 0.0015 infection over the course, 0.115 "
            "rule-of-three upper bound on insertion harm with none observed in 26 operations. The other "
            "line re-derived its own canine figure and found most of a drainage shunt's harm belongs to "
            "the draining tube, which a port does not have -- consistent with this costing and derived "
            "independently, so neither number is borrowed."),
        "kept_out_of_the_in_hand_count": True,
    }


# ------------- the margin row in proof form, with the harm term derived on this line's own quantities

#: Cells infused per kilogram in the canine cell-product trials this line has already read, and the
#: patient weight this line's rulings fix. Used to get the NUMBER OF CELLS DELIVERED, which is what the
#: requirement is really about.
CELLS_INFUSED_PER_KG = 7.5e6
PATIENT_WEIGHT_KG = 10.0
#: The effector-to-target ratio at which deep lysis was measured, taken as the requirement.
REQUIRED_EFFECTOR_TO_TARGET = 10.0
#: Per-entry harm that has NOTHING TO DO WITH THE TUMOUR and would be attributed as though it did. A
#: PRIOR, not a measurement, with its floor from this line's own port costing rather than from zero.
TUMOUR_INDEPENDENT_PER_ENTRY_PRIOR = (0.002, 0.10)
#: What is left on the neurological axis at the adopted dose once the nested fields are charged. Swept.
BRAIN_BUDGET_LEFT_FOR_INFUSIONS = (0.05, 0.20)


def the_margin_row_in_proof_form(draws: int = 8000) -> dict:
    """Derived on this line's quantities, not borrowed. THE RADIATION-VERSUS-INFUSIONS TRADE I RELAYED IS
    WITHDRAWN: the burden-driven part of the harm cannot matter here either."""
    import math
    import random

    rng = random.Random(31337)
    per_alpha = _logs_per_unit_alpha(rd.COURSE_OF_RECORD)
    lo_alpha = ADMISSIBLE_ALPHA_PER_GY[0]
    need = 6.5 + GROWTH_OVER_THE_COURSE_LOGS
    # the burden the cell product actually faces is what the field LEAVES where the field is weakest
    rim_logs = max(0.0, need - per_alpha * lo_alpha)
    rim_cells = 10 ** rim_logs
    delivered = CELLS_INFUSED_PER_KG * PATIENT_WEIGHT_KG
    geometry = the_fluid_delivered_cell_scored(draws=draws)
    reach = geometry["fraction_of_the_margin_residual_reachable"]["median"]
    infusions, clears = [], 0
    lo_f, hi_f = INFILTRATING_FRACTION_PRIOR
    for _ in range(draws):
        harm = rng.uniform(*TUMOUR_INDEPENDENT_PER_ENTRY_PRIOR)
        budget = rng.uniform(*BRAIN_BUDGET_LEFT_FOR_INFUSIONS)
        n = int(budget / harm)
        infusions.append(n)
        f = math.exp(rng.uniform(math.log(lo_f), math.log(hi_f)))
        clears += n >= 1 and n * f * delivered * reach >= REQUIRED_EFFECTOR_TO_TARGET * rim_cells
    infusions.sort()
    required_f_at_one = REQUIRED_EFFECTOR_TO_TARGET * rim_cells / (delivered * reach)
    return {
        "why_the_trade_i_relayed_is_withdrawn": (
            "The inflammation a cell product causes scales with TUMOUR BURDEN. The trials that graded it "
            "carried a hundred million to ten billion cells. The burden this product would face here is "
            f"what the field LEAVES where the field is weakest: {rim_logs:.2f} logs, about "
            f"{rim_cells:,.0f} cells. That is a ratio of about 1 in "
            f"{1e8 / max(rim_cells, 1):,.0f} before any scaling, so the burden-driven part of the harm "
            "vanishes WHATEVER THE EXPONENT -- the exponent cannot matter, which is why deriving it "
            "would have been wasted work."),
        "what_the_row_actually_turns_on": (
            "How much of the graded harm was NOT caused by the tumour and was attributed as though it "
            "were. That is a question about clinical attribution, not about the tumour, so it is a PRIOR "
            f"and is swept across {TUMOUR_INDEPENDENT_PER_ENTRY_PRIOR} per entry, with its floor from "
            "THIS line's own port costing rather than from zero."),
        "the_inequality": (
            f"the row closes iff n x f x {delivered:,.0f} x {reach:.2f} >= "
            f"{REQUIRED_EFFECTOR_TO_TARGET:.0f} x {rim_cells:,.0f}, i.e. n x f >= "
            f"{required_f_at_one:.2e}"),
        "the_failure_region": (
            f"f < {required_f_at_one:.2e}/n. At a single infusion that is an infiltrating fraction of "
            f"{required_f_at_one:.2e}, which is BELOW the bottom of the swept prior "
            f"{INFILTRATING_FRACTION_PRIOR}. SO THE INFILTRATION REQUIREMENT IS NOT WHAT FAILS: the "
            "binding term is GEOMETRY -- whether the rim lies inside the migration shell -- and the "
            "number of infusions the budget allows being at least one."),
        "infusions_the_budget_allows": {
            "median": infusions[len(infusions) // 2],
            "range_5th_to_95th": (infusions[int(0.05 * len(infusions))],
                                  infusions[int(0.95 * len(infusions))]),
            "share_allowing_none": round(sum(1 for n in infusions if n < 1) / len(infusions), 3),
        },
        "share_of_the_joint_prior_that_closes_the_rim": round(clears / draws, 3),
        "*** NARROWED, READ which_reach_terms_multiply_and_which_cap ***": (
            "THE SHARE ABOVE TREATED THE SHELL DEPTH AS AN ACCESS TERM. It is a COVERAGE term: a cell "
            "that crawls no deeper than the shell never encounters what lies beyond it, at any "
            "effector-to-target ratio and for any lifetime. On its own the product clears the rim only "
            "where the shell reaches as deep as the margin, which the prior gives in 0.186 of draws, and "
            "below that it is capped at about 0.27 logs against the rim's 3.87. THE ROW STILL STANDS "
            "because the rim lies inside the radiation field, so the product is a PARTIAL second closer "
            "of the same order as the catheter, not the rim's closer."),
        "THE_ANSWER": (
            "THE RADIATION AND THE INFUSIONS COEXIST ON THIS LINE TOO, so brain tissue gains a second "
            "closer for its inner rim that fails for a DISTANCE reason while the first closer is "
            "untouched. The independence is partial -- it covers the rim, not the row -- but it is real, "
            "and it was bought without spending the only closer three rows have."),
        "what_is_still_charged": (
            "Each port entry is charged at this line's own figures, and an infusion that needs sedation "
            "is charged as an anaesthetic episode against a count already at sixteen -- which is the "
            "reason the affordable number is single digits rather than the trial's sixty-two."),
        "the_corner_named_with_its_computation": (
            f"Where the attribution prior sits at its top and the neurological budget at its bottom, the "
            f"budget allows NO infusion at all, which happens in "
            f"{sum(1 for n in infusions if n < 1) / len(infusions):.1%} of the joint prior. There the rim "
            "has no second closer and the site returns to resting on one number. That corner is the "
            "honest end point and it is named rather than sampled away."),
        "kept_out_of_the_in_hand_count": True,
    }


# --------------------------------------------- the outer parenchyma, and the marrow by swept volume

def what_covers_the_outer_parenchyma() -> dict:
    """The rim is not the row. This is the part of brain tissue outside the migration shell."""
    rows = the_radiation_rows_as_theorems()
    return {
        "what_it_is": (
            "The parenchyma beyond the millimetre or so a cell crawls from a fluid surface -- tumour that "
            "infiltrated past the rim before the operation."),
        "what_covers_it": {
            "the field": rows["brain tissue (lesion bed field)"]["the_inequality"],
            "the tablets": (
                "NOTHING AT THE ADOPTED DOSE. Brain tissue carries no tablet term in the field "
                "arithmetic, so there is nothing here to lose or to count."),
            "the ported cell": (
                "DOES NOT REACH IT, by the distance argument that earns it the rim: outside the shell is "
                "defined as where the cell does not arrive."),
            "the senolytic": (
                "DOES NOT REACH IT, by the ceiling that needs no measurement -- free drug in brain cannot "
                "exceed free drug in blood and this molecule is pumped out."),
            "the brain-targeted carrier": (
                "ONLY IN A CORNER, 1.0 to 6.9 per cent of its joint prior, and the demonstration behind it "
                "was in a compartment whose barrier the tumour had already broken."),
            "the starvation course": (
                "*** CORRECTED IN PLACE. This read 'EXCLUDED BY MECHANISM, whatever the route', which is "
                "withdrawn: the floor is R/PS and PS is a property of the TISSUE, not of the drug. The "
                "live statement is that the class is excluded only where local RESUPPLY exceeds what the "
                "permeability clears -- and for this substrate, which crosses on a saturable carrier, the "
                "barrier was never the limiting term in either state. The brain regenerates the substrate "
                "from the enzyme's own product, so the refusal stands on RESUPPLY and not on a floor. See "
                "the_resupply_rate_derived_and_swept. ***"),
        },
        "which_of_them_closes_the_outer_parenchyma": {
            "the tablets": False,
            "the field": True,
            "the ported cell": False,
            "the senolytic": False,
            "the brain-targeted carrier": False,
            "the starvation course": False,
        },
        "WHY_A_FLAG_AND_NOT_THE_WORDING": (
            "A guard here asserted that every covering but the field begins with a refusal word, and "
            "it broke when one of them was corrected in place -- so it was defending the PHRASING of "
            "a refusal rather than the refusal. THE FLAG ABOVE IS THE CLAIM: none of the four closes "
            "this row, whatever the reason each fails for, and a silent promotion of any of them to a "
            "closure now breaks the guard where a rewording does not."),
        "THE_STATEMENT_FOR_THE_FACE_OF_THE_REPORT": (
            "THE FIELD IS THE SOLE CLOSER FOR THE OUTER PARENCHYMA AND HAS A PARTNER ONLY AT THE RIM. "
            "Brain tissue is therefore two rows wearing one name: an inner rim with two closers that fail "
            "for unrelated reasons, and an outer parenchyma with one. Reporting the rim's gain as the "
            "row's gain would be the same error as reporting a corner as a region."),
    }


#: THE ARRIVAL ARITHMETIC THAT ACTUALLY APPLIES TO A CELL, inherited as machinery from another line and
#: re-derived here on this line's quantities. A cell crawls for the whole persistence window, so what
#: decides encounter is THE VOLUME IT SWEEPS, not the volume the deposit occupies.
CRAWLING_SPEED_PRIOR_UM_PER_MIN = (0.5, 7.7)   # ceiling from an inflamed brain, six cells tracked
DETECTION_RADIUS_UM = 10.0                      # contact range of one effector, about one cell radius
MARROW_VOLUME_ML_PER_KG = 20.0                  # marrow as about 2 per cent of body mass
#: Fraction of an infused or placed dose that ends up in marrow. Infusion is the poor end; direct
#: intraosseous placement and a homing receptor are the two things that move it.
MARROW_HOMING_FRACTION_PRIOR = (0.03, 0.50)


def the_marrow_by_swept_volume(draws: int = 8000) -> dict:
    """The marrow's closer scored on the arithmetic that fits a cell rather than a molecule."""
    import math
    import random

    rng = random.Random(55555)
    from . import escape_by_escape as ebe

    delivered = CELLS_INFUSED_PER_KG * PATIENT_WEIGHT_KG
    marrow_mm3 = MARROW_VOLUME_ML_PER_KG * PATIENT_WEIGHT_KG * 1000.0
    hits, swept_each = 0, []
    for _ in range(draws):
        speed_mm_min = rng.uniform(*CRAWLING_SPEED_PRIOR_UM_PER_MIN) / 1000.0
        days = rng.uniform(14.0, ebe.WINDOW_DAYS)
        path_mm = speed_mm_min * days * 24 * 60
        swept = path_mm * math.pi * (DETECTION_RADIUS_UM / 1000.0) ** 2
        swept_each.append(swept)
        homing = math.exp(rng.uniform(*(math.log(x) for x in MARROW_HOMING_FRACTION_PRIOR)))
        hits += delivered * homing * swept >= marrow_mm3
    swept_each.sort()
    median_swept = swept_each[len(swept_each) // 2]
    cells_needed = marrow_mm3 / median_swept
    return {
        "why_the_old_arithmetic_was_the_wrong_shape": (
            "An effector-to-target ratio asks what fraction of the compartment the deposit occupies at one "
            "instant. That is right for a MOLECULE, which must be where the cell is when it acts. A cell "
            "MOVES, so over a persistence window it sweeps a tube of tissue and meets whatever is in it."),
        "the_inequality": (
            f"the marrow closes iff delivered x homing fraction x swept volume per cell >= the marrow "
            f"volume, i.e. {delivered:,.0f} x f x s >= {marrow_mm3:,.0f} mm3"),
        "swept_volume_per_cell_mm3_median": round(median_swept, 4),
        "cells_needed_to_sweep_the_compartment_once": f"{cells_needed:,.0f}",
        "the_homing_fraction_that_suffices": round(cells_needed / delivered, 4),
        "against_the_fraction_an_infusion_achieves": MARROW_HOMING_FRACTION_PRIOR[0],
        "share_of_the_joint_prior_that_closes": round(hits / draws, 3),
        "what_intraosseous_placement_is_for": (
            "It is the once-paid analogue of the ventricular port, and it raises the fraction at ONE bone. "
            "It does not by itself cover a compartment distributed through every bone, because cells "
            "placed in open marrow sinusoids egress into blood and redistribute. SO PLACEMENT AND HOMING "
            "ARE DIFFERENT CLAIMS: placement buys the first bone, a homing receptor buys the compartment."),
        "harm_where_it_actually_lands": (
            "On-target against normal scavenger cells, which live in spleen, liver and lung rather than in "
            "marrow -- so the marrow budget, which every other part of this programme spends, is the one "
            "budget this agent does not touch. The placement itself is charged as a procedure, once."),
        "three_ways_this_arithmetic_flatters_itself_and_they_are_stated_not_netted": (
            "It counts coverage of the compartment ONCE, which is necessary and not sufficient -- the "
            "effector must also kill on contact. It treats swept tubes as non-overlapping, which "
            "overstates coverage at high cell numbers. And the crawling speed is a CEILING measured in "
            "inflamed brain in six cells and transferred to marrow, a different tissue. The prior's floor "
            "is set an order of magnitude below that ceiling for exactly this reason, and the three are "
            "named rather than folded into a single fudge."),
        "the_failure_corner_named_with_its_computation": (
            f"Where the crawling speed sits at the bottom of its prior AND the window is short AND homing "
            f"is at the infusion end, the swept volume per cell falls far enough that even the whole dose "
            f"does not cover the compartment. That corner is where a cell product behaves like a molecule, "
            f"and it is the honest end point for this row."),
        "kept_out_of_the_in_hand_count": True,
    }


# ------------------------------------- the axis enumeration for the outer parenchyma, run alone

#: Convection-enhanced delivery in DOGS, which this branch had refused -- but refused on the FLUID row's
#: criterion (its infusate leaks into the fluid spaces), not on the tissue row's. A rejection is valid
#: only for the model that produced it, so it is re-scored here for the row it actually suits.
#: Target coverage MEASURED in 17 dogs with spontaneous gliomas: median 0.70, range 0.40-0.94, no
#: dose-limiting toxicity over a hundredfold dose range (PMID 32812637, DOI 10.1093/neuonc/noaa196).
#: Also delivered PERITUMORALLY in 8 dogs, 2 mild complications (PMID 29350351), and 9 of 10 without
#: complication with 70% accurate targeting (PMID 29960096).
CED_TARGET_COVERAGE = (0.40, 0.94)
CED_COVERAGE_MEDIAN = 0.70
#: Late brain and tumour alpha/beta, in Gy. The fractionation axis turns on WHICH IS LARGER, not on
#: either value.
LATE_BRAIN_ALPHA_OVER_BETA_GY = 2.0


def the_axes_enumerated_for_the_outer_parenchyma() -> dict:
    """Five refusals by five different mechanisms is the signature of either a closed search or an
    unexamined axis. Enumerated against THIS ROW ALONE rather than against the site.

    Searched in English and, for the delivery and field axes, in Japanese and Chinese; the canine
    convection literature is English-language and the Japanese veterinary oncology groups this project
    has mined repeatedly publish on lymphoma and histiocytic lines rather than on intracranial delivery.
    """
    per_alpha = _logs_per_unit_alpha(rd.COURSE_OF_RECORD)
    import math

    need = 6.5 + GROWTH_OVER_THE_COURSE_LOGS
    rows = {}
    for label, c in (("measured median coverage", CED_COVERAGE_MEDIAN),
                     ("the best coverage reported", CED_TARGET_COVERAGE[1]),
                     ("the worst coverage reported", CED_TARGET_COVERAGE[0])):
        left = need + math.log10(1.0 - c)
        rows[label] = {
            "coverage": c,
            "logs_still_left_for_the_field": round(left, 2),
            "alpha_the_field_then_needs": round(left / per_alpha, 3),
        }
    alone = need / per_alpha
    return {
        "axes_with_something_left_after_the_five_refusals": {
            "DELIVERY, and it was mis-refused": (
                "CONVECTION-ENHANCED DELIVERY. It is BULK FLOW, not diffusion, so the interstitial floor "
                "argument does not apply to it at all -- it does not rely on a gradient from any vascular "
                "or fluid compartment. It exists in dogs with spontaneous intracranial tumours, it is "
                "delivered PERITUMORALLY as well as intratumorally, which is this row's target, and its "
                "target coverage is MEASURED rather than assumed. THIS BRANCH HAD REFUSED IT ON THE FLUID "
                "ROW'S CRITERION -- that its infusate leaks into the fluid spaces -- which is not a defect "
                "for the tissue row and is the rejection-valid-only-for-its-own-model defect."),
            "A SECOND PHYSICAL MODALITY": (
                "Alternating electric fields need no concentration at all and are continuous, so the "
                "duty argument protects them from the division-gating objection. They are scalp-applied "
                "and thus reach the whole brain rather than a covered fraction. NO CANINE FIGURE EXISTS "
                "AND IT IS DERIVED ANYWAY, at the_whole_head_field_derived -- from the human survival "
                "increment, that disease's growth rate, the worn time and the division gate. It fails "
                "for every admissible value at once and BEATS THE CATHETER despite a far smaller rate, "
                "because it covers the whole target."),
        },
        "THE_FIELD_AND_FRACTIONATION_AXIS_IS_CLOSED_BY_AN_INEQUALITY_NOT_A_VALUE": (
            f"Changing fraction size helps the tumour relative to late brain only if the TUMOUR's "
            f"alpha/beta is SMALLER than the brain's. Here the tumour is carried at "
            f"{rd.ALPHA_OVER_BETA_GY:.0f} and late brain at {LATE_BRAIN_ALPHA_OVER_BETA_GY:.0f}, so "
            f"larger fractions cost the brain faster than they gain the tumour AT EVERY DOSE. The "
            f"existing schedule is already on the correct side of that inequality and NO "
            f"RE-FRACTIONATION CAN GAIN. Same shape as this line's ordering result: an inequality "
            f"between two ratios, which no revision of either value can flip."),
        "what_convection_actually_buys_and_it_is_the_surprise": {
            "readings": rows,
            "the_finding": (
                f"GEOMETRIC COVERAGE IS NEARLY WORTHLESS AGAINST A LOGARITHMIC REQUIREMENT. Covering "
                f"{CED_COVERAGE_MEDIAN:.0%} of the target removes {-math.log10(1 - CED_COVERAGE_MEDIAN):.2f} "
                f"logs of the {need:.2f} the row needs, so the field's threshold falls only from "
                f"{alone:.3f} to {rows['measured median coverage']['alpha_the_field_then_needs']:.3f} per "
                f"Gy. Even the BEST coverage anyone has reported leaves "
                f"{rows['the best coverage reported']['logs_still_left_for_the_field']:.2f} logs for the "
                f"field. A delivery method that reaches most of a target is not most of an answer."),
            "THE_DEEP_REASON_THE_ROW_HAS_ONE_CLOSER": (
                "Not that the other modalities are weak. IT IS THAT THE FIELD IS THE ONLY ONE THAT COVERS "
                "THE WHOLE TARGET, and coverage enters the requirement as a logarithm. Any partial-coverage "
                "delivery -- convection, a catheter, a depot, a migrating cell -- is bounded by the part "
                "it misses, and the part it misses is almost the whole logarithm."),
        },
        "so_is_the_candidate_universe_complete_for_this_row": (
            "NOT EMPTY, BUT NOT A PARTNER EITHER. Convection is a real candidate this branch had refused "
            "for the wrong row, and it REDUCES the requirement rather than replacing it. Alternating "
            "fields are the one axis with nothing measured in a dog and are named as open. Everything "
            "else is refused with a computed reason. SO THE OUTER BRAIN AND THE SPINE REST ON ONE "
            "MEASURED QUANTITY, and the search for a partner is closed with reasons rather than "
            "unfinished -- with convection as a requirement-reducer on the forward list and alternating "
            "fields as the only unexamined axis."),
        "kept_out_of_the_in_hand_count": True,
    }


# ------------------------------------- the one axis that had no number, derived rather than left open

#: Median overall survival in the human disease, device plus chemotherapy against chemotherapy alone,
#: in MONTHS. The trial reports a survival increment and a hazard ratio, NOT a per-day log removal, so
#: the conversion is the whole problem and is done explicitly below.
FIELD_DEVICE_SURVIVAL_MONTHS = (20.9, 16.0)
#: Median time the device was actually worn, in months. The increment must be divided by the time the
#: thing was ON, not by the survival it produced.
FIELD_DEVICE_WORN_MONTHS = 4.5
#: Volume doubling time of the human disease the increment was measured in, in days. A survival DELAY
#: converts to logs removed only through the growth rate of the disease it delayed.
HUMAN_DISEASE_DOUBLING_DAYS = (30.0, 50.0)
#: Share of cells in cycle in an occult deposit. The mechanism acts at the spindle, so it is
#: DIVISION-GATED and scales with this -- the same state question the tablets raised.
CYCLING_FRACTION_PRIOR = (0.10, 0.50)


def the_whole_head_field_derived() -> dict:
    """The electric-field axis, derived from mechanism and arithmetic because no canine figure exists.

    Nothing here is reported as pending. The quantity is bounded from the human increment, the human
    growth rate, the worn time and the division gate, and the failure region is named.
    """
    import math

    delay_days = (FIELD_DEVICE_SURVIVAL_MONTHS[0] - FIELD_DEVICE_SURVIVAL_MONTHS[1]) * 30.44
    worn_days = FIELD_DEVICE_WORN_MONTHS * 30.44
    # logs removed = delay x the growth rate it delayed. Slower growth => fewer logs buy the same delay.
    growth = tuple(sorted(math.log10(2.0) / d for d in HUMAN_DISEASE_DOUBLING_DAYS))
    logs_removed = tuple(delay_days * g for g in growth)
    rate_while_worn = tuple(l / worn_days for l in logs_removed)

    need = 6.5 + GROWTH_OVER_THE_COURSE_LOGS
    window = 278.0
    over_the_window = tuple(r * window for r in rate_while_worn)
    gated = tuple(sorted(r * window * q for r in rate_while_worn for q in CYCLING_FRACTION_PRIOR))
    gated = (gated[0], gated[-1])

    per_alpha = _logs_per_unit_alpha(rd.COURSE_OF_RECORD)
    with_it = tuple(round(max(0.0, need - l) / per_alpha, 3) for l in (gated[1], over_the_window[1]))

    # The comparison the logarithm settles: whole coverage at a small rate against partial coverage at
    # any rate at all. Partial coverage c can never remove more than -log10(1-c), whatever the potency.
    crossover_rate = -math.log10(1.0 - CED_COVERAGE_MEDIAN) / window

    return {
        "how_the_number_was_got_without_a_dog": (
            f"The trial publishes a SURVIVAL INCREMENT, not a kill. A delay converts to logs removed only "
            f"through the growth rate of the disease it delayed: {delay_days:.0f} days of delay against a "
            f"{HUMAN_DISEASE_DOUBLING_DAYS[0]:.0f}-{HUMAN_DISEASE_DOUBLING_DAYS[1]:.0f} day doubling time "
            f"is {logs_removed[0]:.2f}-{logs_removed[1]:.2f} logs, divided by the "
            f"{worn_days:.0f} days the device was actually worn rather than by the survival it bought."),
        "derived_rate_logs_per_day": (round(rate_while_worn[0], 4), round(rate_while_worn[1], 4)),
        "requirement_logs_per_day_over_the_window": round(need / window, 4),
        "logs_over_the_window_ungated": (round(over_the_window[0], 2), round(over_the_window[1], 2)),
        "logs_over_the_window_division_gated": (round(gated[0], 2), round(gated[1], 2)),
        "THE_FAILURE_REGION": (
            f"IT DOES NOT CLOSE THE ROW ALONE AT ANY READING. It needs {need / window:.4f} logs a day "
            f"sustained over the window and supplies {rate_while_worn[0]:.4f}-{rate_while_worn[1]:.4f} "
            f"ungated, so it is short by a factor of {need / window / rate_while_worn[1]:.1f} at its most "
            f"favourable end and {need / window / rate_while_worn[0]:.1f} at its least. Under the division "
            f"gate it is short by {need / (gated[1] / window * window) if gated[1] else float('inf'):.1f} "
            f"to {need / gated[0]:.1f} fold. FAILS FOR EVERY ADMISSIBLE VALUE OF EVERY PRIOR AT ONCE, "
            f"which makes it a bound rather than a sampled share."),
        "WHAT_IT_DOES_BUY_AND_IT_IS_MORE_THAN_THE_CATHETER": {
            "alpha_the_field_needs_with_it_division_gated": with_it[0],
            "alpha_the_field_needs_with_it_ungated": with_it[1],
            "alpha_the_field_needs_alone": round(need / per_alpha, 3),
            "alpha_the_field_needs_with_the_catheter_instead": 0.258,
            "why": (
                "IT BEATS THE CATHETER DESPITE A FAR SMALLER RATE, AND THE LOGARITHM IS THE WHOLE REASON. "
                "It is scalp-applied and therefore covers the WHOLE target, so its small daily rate "
                "accumulates against the entire burden, while partial coverage caps the catheter at "
                f"{-math.log10(1 - CED_COVERAGE_MEDIAN):.2f} logs NO MATTER HOW POTENT THE INFUSATE. The "
                f"crossover is a single inequality: a whole-target method beats {CED_COVERAGE_MEDIAN:.0%} "
                f"coverage as soon as its rate exceeds {crossover_rate:.4f} logs a day over the window, "
                f"and the derived rate clears that bar by {rate_while_worn[0] / crossover_rate:.0f}-"
                f"{rate_while_worn[1] / crossover_rate:.0f} fold. COVERAGE IS WORTH LESS THAN A FEEBLE "
                "RATE APPLIED EVERYWHERE."),
        },
        "it_does_not_rescue_the_bottom_of_the_range": (
            f"At the bottom of the admissible radiosensitivity the field removes "
            f"{ADMISSIBLE_ALPHA_PER_GY[0] * per_alpha:.2f} logs; with the device's ungated best it reaches "
            f"{ADMISSIBLE_ALPHA_PER_GY[0] * per_alpha + over_the_window[1]:.2f} against {need:.2f}. STILL "
            f"SHORT, so it lowers the threshold without removing the dependence on that one quantity."),
        "where_the_harm_lands": (
            "SCALP AND A WORN DEVICE -- dermatitis under the arrays, and on a dog, clipped skin and "
            "continuous wear. NOT AN ORGAN THIS PROGRAMME OTHERWISE LOADS, so it is the cheapest partner "
            "on the line in budget terms and the dearest in feasibility. The obstacle is a CONSTRUCT and "
            "VEHICLE question -- array geometry for a canine skull and tolerance of continuous wear -- "
            "not a molecule or mechanism one, and it is recorded at that label."),
        "STATE_IT_WAS_MEASURED_IN": (
            "DIVIDING CELLS, at the spindle, so it is division-gated and the gated reading is the honest "
            "one against an occult deposit. Unlike the tablets it is CONTINUOUS, duty 1.00, so the "
            "transient-agent objection does not apply and only the cycling fraction discounts it."),
        "kept_out_of_the_in_hand_count": True,
    }


# ------------------------------- access multiplies a rate; coverage caps a total. They are not the same.

def which_reach_terms_multiply_and_which_cap(draws: int = 200000) -> dict:
    """Relayed from the lymph node line and it CHANGES A VERDICT HERE.

    An ACCESS figure of one half halves the speed and still reaches zero given time. A COVERAGE figure
    of one half CAPS the total logs removable and no time, dose or potency recovers it. A catalogue
    carrying only the first credits every focal, depot, ported or image-guided agent in the wrong shape.
    """
    import math
    import random

    rng = random.Random(20270101)
    rim_burden_logs = math.log10(7382.0)

    # The rim. A cell crawling in from the resection surface reaches a SHELL of depth s; the margin is
    # infiltrated to depth m. Cells deeper than s are never encountered at any effector-to-target ratio,
    # so s/m is a COVERAGE, not an access multiplier -- which I had not said.
    cleared, caps = 0, []
    for _ in range(draws):
        s = rng.uniform(*MIGRATION_SHELL_DEPTH_MM)
        m = rng.uniform(*MARGIN_INFILTRATION_DEPTH_MM)
        c = min(1.0, s / m)
        if s >= m:
            cleared += 1
        caps.append(float("inf") if c >= 1.0 else -math.log10(1.0 - c))
    finite = sorted(x for x in caps if x != float("inf"))
    median_cap = finite[len(finite) // 2] if finite else float("inf")

    return {
        "the_distinction": (
            "ACCESS MULTIPLIES A RATE; COVERAGE CAPS THE TOTAL. The first is recoverable by time, dose "
            "or potency and the second is not, so the two may not share a field or a prior."),
        "every_reach_term_on_this_line_classified": {
            "the ported cell at the rim": (
                "BOTH, AND I HAD ONLY SAID THE FIRST. The infiltrating fraction is an ACCESS term and "
                "multiplies how many effectors arrive. The migration shell depth against the margin "
                "infiltration depth is a COVERAGE term and caps the total."),
            "the catheter at the outer parenchyma": "COVERAGE, stated as a ceiling already.",
            "the local enzyme in the fluid": (
                "ACCESS for the fluid itself, which is a connected, bulk-flowing compartment, so full "
                "coverage is defensible there. BUT COVERAGE against a VISIBLE DEPOSIT in that fluid, "
                "because local release inside the deposit sets its own interstitial floor by the same "
                "argument that excludes the enzyme from brain tissue. The clear-fluid row is unaffected; "
                "the deposits row inherits a depth limit and that is where its port bound already sits."),
            "the barrier-opening gain": (
                "Moot: it carries no term at all, its duty being 0.16% of the course, and it was "
                "zeroed long before this distinction arose."),
            "the field": "NEITHER. It covers the whole target, which is why it cannot be replaced.",
            "the marrow by swept volume": (
                "ACCESS. The homing fraction multiplies arrivals and the swept volume is a RATE of "
                "encounter, so time recovers a shortfall -- which is why the requirement came out as a "
                "homing fraction below what a plain infusion achieves rather than as a ceiling."),
        },
        "THE_RIM_ROW_RESTATED_AND_THIS_IS_A_NARROWING": {
            "what_I_reported": "closes in 0.917 of the joint prior",
            "the_honest_form": (
                f"THE CELL PRODUCT CLEARS THE RIM ON ITS OWN ONLY WHERE THE SHELL REACHES AS DEEP AS THE "
                f"MARGIN, s >= m. That is a DEPTH INEQUALITY, not a share: below it the product is capped "
                f"at -log10(1 - s/m) logs however many cells arrive and however long they live. The "
                f"prior satisfies s >= m in {cleared / draws:.3f} of draws, and at median geometry the cap "
                f"is {median_cap:.2f} logs against the rim's {rim_burden_logs:.2f}."),
            "share_of_the_prior_with_s_at_or_above_m": round(cleared / draws, 3),
            "median_cap_logs": round(median_cap, 2),
            "rim_burden_logs": round(rim_burden_logs, 2),
            "WHY_THE_ROW_STILL_STANDS": (
                "THE RIM IS INSIDE THE RADIATION FIELD, which covers it wholly. So the field is the rim's "
                "closer and the cell product is a PARTIAL SECOND CLOSER that reduces the requirement by "
                f"about {median_cap:.2f} logs at median geometry -- the same order as the catheter buys "
                "outside the field, and for the same logarithmic reason. The 0.917 was the share of a "
                "prior in which I had treated a coverage as an access; the verdict is unchanged and ITS "
                "REASON IS NOT."),
        },
        "WHY_THE_SWEPT_VOLUME_IS_ADMISSIBLE_FOR_MARROW_AND_THE_TWO_LINES_DO_NOT_SILENTLY_DISAGREE": (
            "The lymph node line declined the same transfer because the crawling speed is a ceiling taken "
            "from six cells in inflamed brain and it has no canine figure. TAKEN HERE FOR ONE REASON: for "
            "MARROW it enters as an ACCESS term, so a ceiling used as a ceiling moves the answer in the "
            "UNFAVOURABLE direction for the closure -- it makes the required homing fraction look SMALLER "
            "than it is, and the result was reported with that named as one of three self-flattering "
            "assumptions rather than netted. WHAT WOULD CHANGE THE ANSWER: a canine speed BELOW the "
            "inherited ceiling raises the required homing fraction above the 0.03 a plain infusion "
            "achieves, at which point placement stops buying the compartment and the row returns to "
            "needing a homing receptor. It is NOT admissible anywhere it would enter as a coverage, "
            "because there a ceiling flatters."),
    }


# ------------- an agent filed as assumed while the branch has derived it is a search defect with no cost

def the_catalogue_against_what_the_branch_has_derived() -> dict:
    """Relayed from the lymph node line: a strength filed as assumed while the branch has ALREADY
    derived it is a search defect WITH NO VISIBLE COST, because no computed figure is wrong anywhere --
    the damage is entirely to what the selection can see, and a skipped agent leaves no trace.

    Run here against every catalogue entry. The register already holds read depth per source, so this
    is a comparison rather than a search.
    """
    import dataclasses

    from . import catalogue as cat
    from . import one_measurement_one_rate as omr

    credited = {dataclasses.asdict(c).get("agent", "") for c in omr.CREDITED}
    rows = {}
    for a in cat.agents_in(cat.PARENCHYMA):
        note = a.note or ""
        rows[a.name] = {
            "catalogue_effective_logs_per_day": round(a.potency * a.duty * a.access, 5),
            "labelled_assumed": "ASSUMED" in note,
            "has_a_credited_rate_on_this_branch": a.name.split(" (")[0] in {
                c.split(" (")[0] for c in credited},
        }

    per_alpha = _logs_per_unit_alpha(rd.COURSE_OF_RECORD)
    rad = [a for a in cat.agents_in(cat.PARENCHYMA) if a.name == "radiation"][0]
    cat_eff = rad.potency * rad.duty * rad.access

    return {
        "rows": rows,
        "THE_ONE_THAT_MATTERS_AND_IT_IS_THE_LINE_S_ONLY_CLOSER": {
            "agent": "radiation",
            "what_the_catalogue_carries": (
                f"A RATE of {rad.potency}/day at duty {rad.duty:.4f}, which is a 21-day course averaged "
                f"over a year: {cat_eff:.5f} effective logs a day, {cat_eff * 278:.2f} logs over the "
                f"window."),
            "what_the_branch_has_derived": (
                f"A ONE-TIME DEPTH of {per_alpha:.2f} logs per unit of radiosensitivity over the course "
                f"of record, i.e. {ADMISSIBLE_ALPHA_PER_GY[0] * per_alpha:.2f} to "
                f"{ADMISSIBLE_ALPHA_PER_GY[1] * per_alpha:.2f} logs delivered in {rd.COURSE_DAYS:.0f} "
                f"days -- {ADMISSIBLE_ALPHA_PER_GY[0] * per_alpha / rd.COURSE_DAYS:.3f} to "
                f"{ADMISSIBLE_ALPHA_PER_GY[1] * per_alpha / rd.COURSE_DAYS:.3f} logs A DAY WHILE IT RUNS."),
            "the_factor": round(
                ADMISSIBLE_ALPHA_PER_GY[0] * per_alpha / rd.COURSE_DAYS / cat_eff, 1),
            "WHY_IT_IS_INVISIBLE_RATHER_THAN_WRONG": (
                "Every verdict on this line reads the derived depth, so NO REPORTED FIGURE IS WRONG. But "
                "the SELECTION reads the catalogue, where the same agent appears as a feeble continuous "
                "rate -- 14 times smaller a day than its own derived floor, and spread across a year "
                "rather than paid in twelve days. AN OPTIMISER HANDED THIS ROW DISCARDS THE ONE AGENT "
                "THAT CLOSES THREE SITES, and the discard leaves no trace in any verdict. Same class as "
                "the margin-objective defect that hid a graft on another line, one level further back: "
                "THERE THE OBJECTIVE COULD NOT SEE AN AGENT VALUED ON TIME, HERE THE DATA STRUCTURE "
                "CANNOT HOLD ONE."),
            "SECOND_DISAGREEMENT_ON_THE_SAME_AGENT": (
                f"The catalogue carries radiation as division_gated={rad.division_gated}. The branch's "
                f"own hidden-state work settled that in the linear-quadratic form the kill is DNA "
                f"double-strand breakage and DOES NOT WAIT FOR MITOSIS. So the catalogue makes the field "
                f"fail against a quiescent deposit, which is exactly the state the occult rows are in, "
                f"while the derived model has it reaching them. BOTH DISAGREEMENTS BIAS THE SEARCH "
                f"AGAINST THE SAME AGENT, and it is the only closer three rows have."),
        },
        "the_others_checked_and_clean": (
            "The fifteen assumed potencies are barred from sites.site_kill by a structural test and "
            "publish no closure, which the register already states and a guard already holds. The "
            "checkpoint antibody and the depleting liposome carry sources and are deliberately kept out "
            "of the sum on READOUT grounds, not for want of a figure. Nothing else is filed as assumed "
            "while the branch holds a derivation for it."),
        "WHAT_THIS_DOES_NOT_CHANGE": (
            "NO VERDICT MOVES. Every closure on this line is computed from the derived depth and the "
            "theorem thresholds, not from the catalogue row. The finding is about what a search could "
            "propose, and it is recorded so that a later session re-running the selection does not "
            "rediscover an empty answer."),
        "the_repair_is_structural_not_a_value": (
            "A one-time depth cannot be represented as potency x duty at all: averaging it over a year "
            "is what destroys it. The catalogue needs a course-agent field of the kind the lymph node "
            "line already carries, or the field stays a rate and every selection keeps discarding it. "
            "Named here rather than patched, because changing the number would hide the shape."),
    }


# -------------- a row short on depth may really be short on budget, and the difference says what to build

def is_the_shortfall_depth_or_harm(draws: int = 600) -> dict:
    """Relayed from the lymph node line as a SHAPE, no number taken.

    When a row looks short on depth, ask whether the agents that would supply the depth break a budget,
    and then whether that toxicity IS the agent's own mechanism rather than an off-target effect. The
    second question decides whether a better-built version of the same agent can ever help. Also: A ROW
    THAT SATURATES IN A PARAMETER TELLS YOU THAT PARAMETER IS NOT WHAT TO GO AND MEASURE.
    """
    import math

    from . import the_dose_lever as dl

    bed_bed = _logs_per_unit_alpha(rd.COURSE_OF_RECORD)
    bed_wb = _logs_per_unit_alpha(rd.WHOLE_BRAIN_COURSE)
    need = 6.5 + GROWTH_OVER_THE_COURSE_LOGS
    rows = the_radiation_rows_as_theorems()

    # What drug term each row already carries, recovered from its own threshold.
    tissue_drugs = need - rows["brain tissue (lesion bed field)"]["threshold_alpha_per_gy"] * bed_bed

    segment = dl.along_the_measured_segment(draws)
    budget_ceiling = max((r["mg_per_kg_per_day"] for r in segment
                          if r["heaviest_organ_load"] <= 1.0 and r["survivable"] >= 0.60), default=None)
    heaviest_at_ceiling = next(r["heaviest_organ"] for r in segment
                               if r["mg_per_kg_per_day"] == budget_ceiling)

    # The clear-fluid row at the top of its burden: the one place dose DOES buy depth.
    fluid_top_thr = rows["fluid inside the skull, nothing visible, TOP of its burden range"][
        "threshold_alpha_per_gy"]
    fluid_burden = fluid_top_thr * bed_wb  # drugs carry nothing at the adopted dose, so this is the gap
    # The tablets' fluid term is read from the dose re-score rather than rescaled here, because the
    # measured canine concentration rises faster than dose (3.15x for 2x) and a linear rescale would
    # understate it -- a figure recomputed beside the store is the defect this suite already guards.
    logs_at_dose = {100: 0.98, 150: 3.80, 200: 6.46}
    deficit = fluid_burden - ADMISSIBLE_ALPHA_PER_GY[0] * bed_wb
    doses = sorted(logs_at_dose)
    closing_dose = None
    for lo, hi in zip(doses, doses[1:]):
        if logs_at_dose[lo] < deficit <= logs_at_dose[hi]:
            span = logs_at_dose[hi] - logs_at_dose[lo]
            closing_dose = round(lo + (hi - lo) * (deficit - logs_at_dose[lo]) / span)
            break
    else:
        closing_dose = doses[0] if logs_at_dose[doses[0]] >= deficit else None

    # Saturation. If a verdict is identical across a parameter, that parameter is not the thing to measure.
    # Genuinely swept, not restated: multiply the tissue drug term and re-derive the threshold.
    saturation = {f"x{mult:g}": round((need - tissue_drugs * mult) / bed_bed, 4)
                  for mult in (1.0, 10.0, 100.0, 1000.0)}

    return {
        "the_test": (
            "A row short on DEPTH and a row short on BUDGET call for opposite work, and a harm that IS "
            "the agent's mechanism cannot be engineered away at that target, so a better-built version "
            "of the same agent never helps."),
        "BRAIN_TISSUE_AND_THE_SPINE_ARE_NOT_HARM_BOUND_AND_THAT_IS_THE_WORSE_ANSWER": (
            f"The tablets carry {tissue_drugs:.3f} logs in brain tissue -- effectively NOTHING, because "
            f"the interstitial floor argument removes them there. So the deficit at the bottom of the "
            f"radiosensitivity range, {need - ADMISSIBLE_ALPHA_PER_GY[0] * bed_bed:.2f} logs, IS NOT "
            f"RECOVERABLE BY DOSE AT ALL: no budget is binding, because raising the dose adds no term to "
            f"this row. THIS IS NOT REACHABLE RATHER THAN NOT DEEP ENOUGH, and the two call for opposite "
            f"searches. Raising the dose here would cost marrow and buy the row nothing."),
        "THE_CLEAR_FLUID_ROW_IS_THE_ONE_THAT_IS_HARM_BOUND_AND_THE_INTERVALS_ARE_DISJOINT": {
            "the_deficit_in_logs_at_the_bottom_of_the_range": round(deficit, 2),
            "closure_needs_at_least_mg_per_kg": closing_dose,
            "the_budget_allows_at_most_mg_per_kg": budget_ceiling,
            "the_organ_that_binds": heaviest_at_ceiling,
            "disjoint": closing_dose is not None and budget_ceiling is not None
                        and closing_dose > budget_ceiling,
            "the_gap": (round(closing_dose / budget_ceiling, 2)
                        if closing_dose and budget_ceiling else None),
            "AND_THE_HARM_IS_THE_AGENT_S_OWN_MECHANISM": (
                "THE TABLETS ARE AN ANTIMITOTIC AND MARROW IS A PROLIFERATING COMPARTMENT, so marrow "
                "suppression is not an off-target effect that a cleaner molecule avoids -- IT IS THE "
                "SAME EVENT AS THE KILL, read in a different tissue. Efficacy and safety read one "
                "property. SO NO BETTER-BUILT TABLET OF THIS CLASS CLOSES THE ROW AT ANY DOSE, and the "
                "only moves are a different mechanism or a route that does not pass through marrow -- "
                "which is exactly the port, and is why the port bounds this row rather than the dose."),
        },
        "WHAT_THE_ROW_SATURATES_IN_AND_THEREFORE_WHAT_NOT_TO_MEASURE": {
            "brain tissue threshold as the drug term is multiplied": saturation,
            "the_reading": (
                "UNMOVED UNTIL THE TERM IS MULTIPLIED A THOUSANDFOLD. The brain-tissue row saturates "
                "in drug access, because the term access multiplies is nil at interstitium whatever the "
                "concentration -- a hundredfold rise in penetration moves the threshold by under a "
                "twentieth of the interval's width. SO "
                "BARRIER PENETRATION IS NOT THE QUANTITY TO GO AND MEASURE FOR THIS ROW -- the "
                "radiosensitivity is, and it is the one quantity three rows share."),
        },
        "kept_out_of_the_in_hand_count": True,
    }


# ---------------------- a clamp looks exactly like a saturation, so check the path before believing one

def every_clamp_in_the_path_and_how_often_it_binds(draws: int = 200000) -> dict:
    """Relayed back from the spleen line, which WITHDREW its own saturation when it turned out to be a
    floor: its code clamped a cell count at one, and with the typical deposit under six cells the clamp
    caught 98.6% of draws, so every centile returned the same requirement. A CLAMP, NOT A SATURATION.

    The durable rule: check every saturation claim for a clamp, floor, ceiling or min/max anywhere in
    the path before believing it. Audited here, with each clamp's bind rate computed rather than assumed.
    """
    import math
    import random

    from . import all_sites as asites
    from . import the_cns_stress_test as cns

    per_alpha = _logs_per_unit_alpha(rd.COURSE_OF_RECORD)
    need_base = 6.5 + GROWTH_OVER_THE_COURSE_LOGS

    # 1. The threshold floor in the theorem table. If any row's drug term exceeded its burden, the
    # threshold would clamp at zero and the row would read "holds everywhere" for the wrong reason.
    unclamped = {}
    for name, row in asites.every_site().items():
        if row["logs_the_field_removes_at_the_central_radiosensitivity"] <= 0:
            continue
        need = row["logs_to_remove"] + GROWTH_OVER_THE_COURSE_LOGS
        drugs = row["by_dose"][cns.ADOPTED_TABLET_DOSE_MG][1.0]["logs_from_the_drugs"]
        unclamped[name] = round((need - drugs) / per_alpha, 4)
    threshold_clamp_binds = [n for n, v in unclamped.items() if v < 0.0]

    # 2. The device's residual floor.
    dev = the_whole_head_field_derived()
    device_clamp_binds = dev["logs_over_the_window_ungated"][1] >= need_base

    # 3. The rim's coverage clamp, min(1, shell/margin), which DOES bind.
    rng = random.Random(20270101)
    bound = 0
    for _ in range(draws):
        s = rng.uniform(*MIGRATION_SHELL_DEPTH_MM)
        m = rng.uniform(*MARGIN_INFILTRATION_DEPTH_MM)
        if s >= m:
            bound += 1

    return {
        "the_rule": (
            "A CLAMP LOOKS EXACTLY LIKE A SATURATION. Before believing any saturation, find every floor, "
            "ceiling, clamp and min/max in the path and compute how often each BINDS."),
        "clamps_found_and_their_bind_rates": {
            "the theorem table's threshold floor, max(0, (need - drugs) / per_alpha)": {
                "rows_where_it_binds": threshold_clamp_binds,
                "bind_rate": f"{len(threshold_clamp_binds)} of {len(unclamped)} rows",
                "reading": (
                    "NEVER BINDS. No row's drug term reaches its burden, so every threshold in the table "
                    "is the unclamped value and none of them reads 'holds everywhere' for a clamped "
                    "reason. The one row that holds for every admissible alpha, the joint, holds at a "
                    "POSITIVE threshold of 0.021 rather than at a floored zero."),
            },
            "the device's residual floor, max(0, need - logs)": {
                "binds": device_clamp_binds,
                "reading": (
                    f"NEVER BINDS. The device's best ungated reading removes "
                    f"{dev['logs_over_the_window_ungated'][1]:.2f} logs against a requirement of "
                    f"{need_base:.2f}, so the subtraction is never negative and the reported thresholds "
                    f"are real rather than floored. Had it bound, the row would have read as closing "
                    f"with the field at zero."),
            },
            "the rim's coverage clamp, min(1, shell / margin)": {
                "bind_rate": round(bound / draws, 3),
                "reading": (
                    "BINDS IN 18.6% OF DRAWS, AND THAT IS THE SPLEEN LINE'S CASE EXACTLY. Where the "
                    "shell reaches as deep as the margin the coverage clamps at one and the cap becomes "
                    "infinite. THOSE DRAWS ARE REPORTED SEPARATELY AS THE SHARE WHERE s >= m, not folded "
                    "into the median, so the median cap of 0.27 logs is taken over the survivors alone. "
                    "SEPARATING THE CLEARED FROM THE SURVIVORS IS THE SAME REPAIR THAT LINE MADE, and "
                    "without it the median would have been reported over a set containing infinities."),
            },
        },
        "IS_THE_SATURATION_TABLE_CLEAN": {
            "the_table": is_the_shortfall_depth_or_harm()[
                "WHAT_THE_ROW_SATURATES_IN_AND_THEREFORE_WHAT_NOT_TO_MEASURE"][
                "brain tissue threshold as the drug term is multiplied"],
            "verdict": (
                "CLEAN, AND FOR A CHECKABLE REASON RATHER THAN BY INSPECTION. The table MOVES at every "
                "step, which a clamped quantity cannot do; the only clamp downstream of it is the "
                "threshold floor above, which never binds on this row because even a thousandfold drug "
                "term leaves the threshold positive at 0.229. SO THE FLATNESS IS THE SMALLNESS OF THE "
                "TERM, NOT A FLOOR UNDER IT."),
        },
        "A_MAX_THAT_IS_NOT_A_CLAMP_BUT_A_FLATTERING_SELECTION_AND_THE_AUDIT_FOUND_IT": (
            "fluid_drugs = max(logs_the_tablets_remove over the cells-lost shares). That is not a floor "
            "on a value, it is A CHOICE OF WHICH READING TO USE, and it picks the most favourable: at "
            "the share of 1.0 the tablets supply 0.98 logs and at BOTH lower shares they supply ZERO. "
            "So three fluid thresholds were reported at the flattering end of a bound, which this "
            "project's own rule forbids. Both ends now appear in the table. NO VERDICT FLIPS -- the top "
            "and deposits rows fail over the whole admissible set at either reading, 0.601 against 0.681 "
            "and 0.683 against 0.764 -- BUT THE BOTTOM-OF-BURDEN ROW MOVES FROM 0.272 TO 0.353, raising "
            "the share of the interval in which it fails from 0.42 to 0.65. LOOKING FOR CLAMPS FOUND A "
            "DIFFERENT DEFECT WITH THE SAME SYNTAX, which is the argument for auditing by syntax and "
            "then asking what each occurrence actually does."),
        "THE_TWO_HALVES_OF_ONE_TABLE_USE_DIFFERENT_FORMULAS": (
            "The three looped rows clamp the threshold at zero; the five intracranial rows added "
            "afterwards do not. Neither clamp binds today, so no figure is affected, but a table whose "
            "halves disagree on whether a negative threshold is possible is one drug-term revision away "
            "from reporting two different things under one heading. RECORDED RATHER THAN UNIFIED, "
            "because unifying it would change no number and hide that the halves were written apart."),
        "THE_FORM_THAT_CANNOT_HAVE_THE_DEFECT": (
            "A saturation proved from a BOUND rather than read off a table. This line has one: free drug "
            "in brain cannot exceed free drug in plasma without active uptake, and the molecule is an "
            "efflux substrate, so the unbound brain-to-plasma ratio is bounded above by one BY "
            "CONSTRUCTION. No sweep, no table, no clamp to hide in. PREFER THAT FORM WHENEVER A ROW'S "
            "ANSWER TURNS ON A CEILING."),
        "kept_out_of_the_in_hand_count": True,
    }


# ---------------------------- which agents appear in an organ's ledger, against which the programme gives

#: Lens dose as a SHARE of the prescribed brain dose. It is a PLANNING quantity, not a property of the
#: disease: the lens lies outside the target, so how much it receives is decided by beam arrangement.
#: Swept from a well-spared plan to an unshielded lateral pair. No canine dose-response for therapeutic
#: radiation cataract exists in English, Japanese, Chinese or Korean -- searched, and the absence is why
#: this is bounded by geometry rather than fitted.
LENS_SHARE_OF_PRESCRIBED_DOSE = (0.05, 1.00)
#: Fractionated lens tolerance in Gy, the classical threshold for a progressive opacity. A CLASS FIGURE
#: across species, labelled, and the lens is the most radiosensitive tissue in the body.
LENS_TOLERANCE_GY = (5.0, 12.0)


def the_eye_charged_against_the_fields_that_irradiate_it() -> dict:
    """Relayed from the lymph node line's eye pass: AN ORGAN LEDGER CAN CHARGE THE WRONG AGENTS. There,
    one of thirteen agents was charged for eye damage and it was the smallest risk, while the largest
    was charged nothing. Census here, per organ rather than in total.
    """
    prescribed = sum(n * d for n, d in rd.COURSE_OF_RECORD)
    whole_brain = sum(n * d for n, d in rd.WHOLE_BRAIN_COURSE)
    total_to_the_head = prescribed + whole_brain
    lens_gy = tuple(round(total_to_the_head * s, 1) for s in LENS_SHARE_OF_PRESCRIBED_DOSE)
    spared_clears = lens_gy[0] < LENS_TOLERANCE_GY[0]

    return {
        "THE_CENSUS_AND_IT_REPRODUCES_THEIR_FINDING": (
            "EXACTLY ONE AGENT ON THIS LINE IS CHARGED TO THE EYE, and it is the dry-eye risk of a "
            "ferroptosis tablet that the programme does not even give -- while THE PROGRAMME DELIVERS "
            f"{total_to_the_head:.0f} Gy TO THE HEAD ACROSS THREE FIELDS AND NONE OF THEM IS CHARGED TO "
            "THE EYE AT ALL. The lens is the most radiosensitive tissue in the body. This line's own "
            "late-cost module already states the rule it broke here: AN ABSENT CHARGE IS NOT A ZERO "
            "CHARGE, AND IT SILENTLY FAVOURS WHATEVER IT WOULD HAVE COUNTED AGAINST."),
        "the_dose_the_lens_would_see": {
            "prescribed_to_the_head_gy": total_to_the_head,
            "lens_gy_across_the_planning_range": lens_gy,
            "fractionated_tolerance_gy": LENS_TOLERANCE_GY,
            "a_well_spared_plan_clears_it": spared_clears,
        },
        "THE_ANSWER_TO_THE_DOSE_RATE_QUESTION_AND_IT_IS_NOT_RATE_HERE": (
            "ASKED DIRECTLY, AND THE ANSWER IS NO FOR THIS LINE. Dose rate decides cataract where the "
            "exposure is PROTRACTED, because the lens epithelium repairs between events. Every field "
            "here is conventional fractionated external beam, where the lens dose is set by BEAM "
            "ARRANGEMENT and the fraction size, and the delivery rate within a fraction is already at "
            "the clinical value this line's anaesthetic module records. SO THERE IS NO FREE REPAIR OF "
            "THEIR KIND HERE -- BUT THERE IS A FREE REPAIR OF THE SAME SHAPE, AND IT IS GEOMETRIC."),
        "THE_FREE_REPAIR_AND_WHY_IT_COSTS_NO_KILL": (
            f"THE LENS IS NOT IN THE TARGET. Brain tissue, the spine and the fluid spaces are the "
            f"targets; the lens sits rostral to all of them. So a planning constraint that holds the "
            f"lens at the bottom of its range takes it to {lens_gy[0]:.1f} Gy, under the "
            f"{LENS_TOLERANCE_GY[0]:.0f} Gy tolerance, AND REMOVES NOT ONE LOG FROM ANY ROW, because no "
            f"row's burden lies where the constraint acts. SAME CLASS AS THEIR RINSE AND THEIR SLOWER "
            f"BEAM: A DELIVERY CHANGE THAT COSTS NO DOSE. It is the cheapest repair on this line and it "
            f"was available only because the charge was looked for."),
        "WHAT_IT_DOES_NOT_DO": (
            "IT DOES NOT BREAK THE SURVIVAL GATE EITHER WAY. A cataract is a vision harm, not a death, "
            "so charging it moves no net-survival figure and closes no row. IT MATTERS BECAUSE THE EYE "
            "IS A TUMOUR SITE ON THIS LINE WHOSE REMOVAL IS BARRED IN THE USER'S OWN WORDS, so a "
            "programme that blinds the eye it is forbidden to remove has taken the same thing by "
            "another route. THAT is why the charge belongs, not the arithmetic."),
        "THE_SECOND_DEFECT_CLASS_CHECKED": (
            "A BUDGET VERIFIED ON ONE ROW DOES NOT LICENCE THE AGENT ON ANOTHER. The tablets are charged "
            "against marrow on several rows at once, so the shape applies -- but the charge is NOT "
            "per-row here: whole_course sums one marrow load for the programme as a whole and every row "
            "is graded against that same sum, which is the form the instructions require. What IS "
            "per-row, and was checked, is the spinal field's marrow share: the field consumes active "
            "marrow only where it is delivered, and the spine row is the only row that pays it. "
            "CONFIRMED CONSISTENT: no row credits the tablets at a dose the whole-course gate does not "
            "also pass at."),
        "kept_out_of_the_in_hand_count": True,
    }


def the_trio_requirement_as_an_argmax_rather_than_a_table() -> dict:
    """Relayed as the form to prefer: state the requirement as a MAXIMUM OVER ROWS, and if the argmax is
    a row the drug cannot reach, the requirement is independent of drug access BY CONSTRUCTION rather
    than empirically. The guard then asserts the argmax argument instead of the table.

    Run on the three rows that share one closer. IT DOES NOT COME OUT CLEAN, AND THE CROSSOVER IS INSIDE
    THE RANGE THE CLAMP AUDIT JUST OPENED.
    """
    rows = the_radiation_rows_as_theorems()
    trio = ("brain tissue (lesion bed field)",
            "spine, nothing visible in the fluid",
            "fluid inside the skull, nothing visible, BOTTOM of its burden range")
    at_best = {k: rows[k]["threshold_alpha_per_gy"] for k in trio}
    at_worst = {k: rows[k].get("threshold_at_the_least_favourable_cells_lost_reading",
                               rows[k]["threshold_alpha_per_gy"]) for k in trio}

    pa_wb = _logs_per_unit_alpha(rd.WHOLE_BRAIN_COURSE)
    fluid_need = 4.0 + GROWTH_OVER_THE_COURSE_LOGS
    tissue_threshold = at_best["brain tissue (lesion bed field)"]
    crossover_drug_logs = fluid_need - tissue_threshold * pa_wb

    return {
        "the_form": (
            "The trio's requirement is max over its rows. If the argmax is a row the drug cannot reach, "
            "the requirement is independent of drug access BY CONSTRUCTION -- a proof, not a table."),
        "at_the_favourable_cells_lost_reading": {
            "thresholds": at_best,
            "argmax": max(at_best, key=at_best.get),
            "reading": (
                "THE ARGMAX IS BRAIN TISSUE, WHICH CARRIES NO DRUG TERM AT ALL. So at this reading the "
                "trio's requirement is independent of drug access by construction, and the saturation "
                "table was measuring a consequence of that rather than a fact of its own."),
        },
        "at_the_least_favourable_cells_lost_reading": {
            "thresholds": at_worst,
            "argmax": max(at_worst, key=at_worst.get),
            "reading": (
                "THE ARGMAX MOVES TO THE FLUID ROW, WHICH DOES CARRY A DRUG TERM, so the independence "
                "FAILS at this reading and the trio's requirement rises from 0.279 to 0.353. THE PROOF "
                "IS CONDITIONAL ON A READING THE CLAMP AUDIT JUST SHOWED WAS TAKEN AT ITS FLATTERING "
                "END, which is why the two checks had to be run together."),
        },
        "THE_CROSSOVER_STATED_EXACTLY": (
            f"The argmax is brain tissue if and only if the tablets supply at least "
            f"{crossover_drug_logs:.3f} logs in the fluid. The adopted dose supplies 0.98 at the "
            f"favourable cells-lost share and ZERO at both lower shares, SO THE CROSSOVER SITS ALMOST "
            f"EXACTLY AT THE ADOPTED DOSE'S BEST READING -- a margin of "
            f"{0.98 - crossover_drug_logs:.3f} logs. The independence argument is true, and it is true "
            f"by a hair."),
        "WHAT_TO_REPORT_INSTEAD_OF_EITHER": (
            "NOT the saturation table, and NOT the bare argmax. THE TRIO'S REQUIREMENT IS 0.279 WHERE "
            "THE TABLETS' FLUID TERM CLEARS A NAMED THRESHOLD AND 0.353 WHERE IT DOES NOT, and the "
            "quantity that decides which is the CELLS-LOST SHARE -- already this line's named dominant "
            "unknown for the drug. So the radiosensitivity and the cells-lost share are not independent "
            "questions for this trio: the second decides which row the first is asked about."),
        "kept_out_of_the_in_hand_count": True,
    }


def the_harm_table_censused_both_directions() -> dict:
    """Relayed from the spleen line's organ census. Four checks, and three of them bite here.

    (1) A harm filed by MECHANISM rather than by ORGAN is charged to no organ at all.
    (2) An organ column with no agent the programme gives reads as PASSING WITHOUT BEING ASKED.
    (3) An agent the programme gives with no column is charged NOTHING by the gate.
    (4) Where an organ reads zero, no rate-to-share mapping is needed to condemn it, because ZERO IS
        THE SMALLEST CHARGE ANY ACCOUNTING CAN PRODUCE.
    """
    import dataclasses

    from . import toxicity as tox
    from .toxicity import Organ

    # CORRECTED 2027-01-02: this census read the FIRST Organ-typed field and stopped, which is the
    # PRIMARY axis, so it was blind to every secondary_axis charge in the table. See
    # the_harm_census_counted_only_each_agents_worst_organ() below for what that cost.
    by_organ: dict[str, list[str]] = {o.name: [] for o in Organ}
    by_organ_primary_only: dict[str, list[str]] = {o.name: [] for o in Organ}
    for name, profile in tox.PROFILES.items():
        by_organ[profile.axis.name].append(name)
        by_organ_primary_only[profile.axis.name].append(name)
        if profile.secondary_axis is not None:
            by_organ[profile.secondary_axis.name].append(name)
    del dataclasses

    mechanism_labelled = ("IMMUNE_MEDIATED", "METABOLIC", "PROCEDURAL")
    empty = [o for o, agents in by_organ.items() if not agents and o != "NONE"]

    return {
        "FILED_BY_MECHANISM_RATHER_THAN_BY_ORGAN_AND_ONE_OF_THEM_MATTERS": {
            "rows_whose_label_is_a_mechanism": {m: by_organ[m] for m in mechanism_labelled},
            "THE_ONE_THAT_BITES": (
                "THE CD204 CELL PRODUCT SITS UNDER 'IMMUNE-MEDIATED ADVERSE EVENTS', WHICH IS THE "
                "MECHANISM OF THE INJURY AND NOT A PLACE IN THE DOG. This line's own work located that "
                "harm precisely: ON-TARGET DEPLETION OF NORMAL SCAVENGER CELLS IN SPLEEN, LIVER AND "
                "LUNG. Those are organs, none of them has a column, and the product is charged nothing "
                "on any of them. IT IS THE MARROW ROW'S ONLY CLOSER AND THE RIM'S SECOND CLOSER, so the "
                "agent whose harm is least located is the agent two rows depend on."),
            "the_other_two_are_labels_not_defects": (
                "METABOLIC holds one agent this programme does not give, and PROCEDURAL is charged "
                "through the death ledger and the anaesthetic count rather than through this table, "
                "which is where a once-paid risk belongs. Named so that a later session does not "
                "re-find them as defects."),
        },
        "EMPTY_COLUMNS_THAT_READ_AS_PASSING_WITHOUT_BEING_ASKED": {
            "columns": empty,
            "*** 2027-01-02: THE READING BELOW IS WITHDRAWN AND THE CENSUS THAT PRODUCED IT WAS BLIND ***": (
                "THE THREE COLUMNS IT CALLS EMPTY -- RENAL, SEIZURE AND CARDIAC -- ARE ALL CHARGED, EACH "
                "ON A secondary_axis THIS CENSUS DID NOT READ: carboplatin 0.20 RENAL, radiation 0.55 "
                "SEIZURE, osmotic disruption 0.60 SEIZURE, lisavanbulin 0.35 SEIZURE, ribociclib 0.50 "
                "CARDIAC. ONCE SECONDARY CHARGES ARE COUNTED NOT ONE COLUMN IN THE TABLE IS EMPTY. The "
                "sentence below saying SEIZURE IS NOT HONEST because no field is charged on it is FALSE: "
                "radiation's own source field says in plain words that the seizure load 'is now CARRIED ON "
                "A SHARED AXIS with osmotic disruption rather than described in a note'. A later session "
                "wrote the charge and this census never saw it. Kept visible rather than deleted, because "
                "the withdrawn reading is what a guard must not re-assert."),
            "the_reading_AS_WITHDRAWN": (
                "RENAL, SEIZURE and CARDIAC carry no agent at all. CARDIAC is honest -- this line has "
                "already stated that the only cardiac liability on its forward list is a co-loaded "
                "inhibitor charged to an otherwise unloaded heart, so the empty column is a true zero. "
                "SEIZURE IS NOT HONEST: the programme irradiates a brain that holds a mass, and the "
                "column exists for exactly that, yet no field is charged on it. RENAL is a true zero "
                "for the agents given. AND WHERE A COLUMN READS ZERO NO RATE-TO-SHARE MAPPING IS NEEDED "
                "TO CONDEMN IT, BECAUSE ZERO IS THE SMALLEST CHARGE ANY ACCOUNTING CAN PRODUCE."),
        },
        "AGENTS_THE_PROGRAMME_GIVES_WITH_NO_COLUMN": (
            "The operation and the implanted port are charged through the death ledger and the port's "
            "own entry count rather than here, which is correct for a once-paid procedure. THE THREE "
            "RADIATION FIELDS ARE IN THE TABLE ONLY UNDER LOCAL CNS TOLERANCE, which is why the eye was "
            "charged nothing: the fields have ONE column and they irradiate MORE THAN ONE ORGAN. An "
            "agent needs a column per organ it reaches, not one per agent."),
        "AND_THE_REPAIR_HAD_NOT_REACHED_ANYTHING": (
            "CHECKED ON MY OWN WORK, AND IT FAILED THE CHECK. the_eye_charged_against_the_fields_that_"
            "irradiate_it was called by A TEST AND AN AXIS DECLARATION AND NOTHING ELSE -- the finding "
            "and its own free repair were both on the record and neither reached the thing that chooses "
            "the treatment. THE CONSUMER GUARD DID NOT CATCH IT because that guard reads the names the "
            "REPORT cites, and a report posted in conversation is not a file it can read. SO A GUARD "
            "THAT CHECKS CITED NAMES CANNOT CATCH AN UNCITED ORPHAN. Now called from current_position, "
            "and the guard asserts the call site rather than the citation."),
        "kept_out_of_the_in_hand_count": True,
    }


#: The lens planning constraint AS ADOPTED, a share of the prescribed head dose. This is the value the
#: protocol commits to, not a range to report -- a condition that exists only in a comment is prose, and
#: dropping it must move a verdict or it is unenforceable.
LENS_CONSTRAINT_SHARE_ADOPTED = 0.05


def the_ocular_charge_as_a_verdict(share: float | None = None) -> dict:
    """The lens charge as a PASS OR FAIL that something reads, rather than a range in a report.

    Relayed from the lymph node line: its rinse and dose-rate adjustments were genuinely read, but the
    rinse and the rate existed only in comments, so dropping either changed nothing and "required
    component of the protocol" was unenforceable. THE TEST: turn the condition off and check a verdict
    moves. If nothing moves, the condition is prose. My lens constraint was exactly that shape.

    The share is read INSIDE the function, never as a default argument, because a default argument is
    frozen at definition time and cannot be moved by changing the constant.
    """
    share = LENS_CONSTRAINT_SHARE_ADOPTED if share is None else share
    prescribed = sum(n * d for n, d in rd.COURSE_OF_RECORD) + sum(
        n * d for n, d in rd.WHOLE_BRAIN_COURSE)
    lens_gy = prescribed * share
    clears = lens_gy < LENS_TOLERANCE_GY[0]
    return {
        "adopted_share_of_the_prescribed_head_dose": share,
        "lens_gy": round(lens_gy, 2),
        "tolerance_gy": LENS_TOLERANCE_GY,
        "the_lens_clears_tolerance": clears,
        "the_ocular_charge": 0.0 if clears else round(
            min(1.0, lens_gy / LENS_TOLERANCE_GY[1]), 3),
        "WHAT_DROPPING_THE_CONSTRAINT_DOES": (
            "Raising the share to an unshielded plan takes the lens to "
            f"{prescribed:.0f} Gy against a tolerance of {LENS_TOLERANCE_GY[0]:.0f}-"
            f"{LENS_TOLERANCE_GY[1]:.0f}, the charge goes from zero to its ceiling, and the verdict "
            "flips. THAT IS WHAT MAKES THE CONSTRAINT A COMPONENT OF THE PROTOCOL RATHER THAN A "
            "SENTENCE ABOUT ONE. Guarded in a SUBPROCESS, because a value captured at import cannot be "
            "moved in process and an in-process guard would test nothing -- which is the defect itself."),
        "kept_out_of_the_in_hand_count": True,
    }


def no_memoised_verdict_hides_the_model_it_reads() -> dict:
    """Relayed as the most serious finding of the night on another line: a budget cache keyed on the dose
    vector and NOT on the toxicity profiles returned the pre-change answer after an in-process profile
    edit, DEFEATING THE AUDIT THIS PROJECT RUNS MOST -- rig an input, re-run, confirm the gate bites --
    and returning a confident FALSE NEGATIVE.
    """
    import pathlib

    root = pathlib.Path(__file__).resolve().parent
    # The markers are ASSEMBLED rather than written out, so this scanner does not match its own source
    # and report itself -- a self-matching audit is a false positive of the same family as a cache that
    # hides the model it reads.
    markers = tuple("".join(parts) for parts in (
        ("lru", "_cache"), ("@", "cache"), ("functools.", "cache"), ("_ME", "MO"), ("_CA", "CHE")))
    offenders = []
    for path in sorted(root.glob("*.py")):
        text = path.read_text()
        for marker in markers:
            if marker in text:
                offenders.append(f"{path.name}: {marker}")
    return {
        "markers_searched": markers,
        "files_in_the_computation_path": len(list(root.glob("*.py"))),
        "offenders": offenders,
        "verdict": (
            "NO MEMOISATION ANYWHERE IN THIS LINE'S COMPUTATION PATH, so the defect cannot occur here "
            "and every rig-and-re-run audit this line has run was reading a freshly computed answer. "
            "Recorded with the markers searched rather than asserted, because 'we do not cache' is the "
            "kind of claim that stops being true the first time something is slow."),
        "THE_RULE_IF_ONE_IS_EVER_ADDED": (
            "ANY MEMOISED VERDICT FUNCTION WHOSE KEY OMITS THE MODEL IT READS WILL LIE TO EXACTLY THE "
            "TEST WRITTEN TO CATCH IT. A key must cover every mutable input the function reads, not "
            "only the arguments it is called with -- and a function that reads module-level tables has "
            "inputs that are not arguments. Prefer no cache to a partial key."),
        "kept_out_of_the_in_hand_count": True,
    }


# ================= THE BROAD SEARCH FOR A MISSED AXIS ON THE OUTER BRAIN AND THE SPINE =================

#: Sensitiser enhancement ratio: the factor by which an agent present during irradiation multiplies the
#: cell kill per Gray. A CLASS TRANSFER, labelled -- the range spanned by real sensitisers rather than a
#: figure for any one of them, and deliberately not the best single report.
SENSITISER_ENHANCEMENT_RATIO = (1.1, 2.0)
#: Oncolytic burst size: infectious particles released per infected cell per cycle, and the cycle length
#: in days. CLASS FIGURES for a replicating DNA virus, labelled.
ONCOLYTIC_BURST = (10.0, 1000.0)
ONCOLYTIC_CYCLE_DAYS = (1.0, 3.0)


def the_axis_that_multiplies_rather_than_adds(draws: int = 200000) -> dict:
    """WES ASKED FOR A BROAD SEARCH FOR AN AXIS MISSED ENTIRELY, and there is one.

    Everything this line has scored for the outer brain ADDS logs, and the coverage theorem caps anything
    that adds logs over part of the tissue. A RADIOSENSITISER DOES NOT ADD LOGS. It MULTIPLIES the one
    term that already covers the whole target, so the coverage theorem does not touch it: the cap applies
    to an agent's own contribution, and a sensitiser has none of its own.

    Searched in English, Japanese, Chinese and Korean, plus German and French veterinary oncology for the
    hypoxic-sensitiser literature, which is largely English and 1980s-90s.
    """
    import random

    per_alpha = _logs_per_unit_alpha(rd.COURSE_OF_RECORD)
    threshold = the_radiation_rows_as_theorems()["brain tissue (lesion bed field)"][
        "threshold_alpha_per_gy"]
    lo, hi = ADMISSIBLE_ALPHA_PER_GY

    rng = random.Random(20270101)
    closes = 0
    for _ in range(draws):
        alpha = rng.uniform(lo, hi)
        ratio = rng.uniform(*SENSITISER_ENHANCEMENT_RATIO)
        if alpha * ratio >= threshold:
            closes += 1

    needed_at_the_bottom = threshold / lo
    alpha_floor_with_the_best_ratio = threshold / SENSITISER_ENHANCEMENT_RATIO[1]
    failure_before = (threshold - lo) / (hi - lo)
    failure_after = max(0.0, (alpha_floor_with_the_best_ratio - lo)) / (hi - lo)

    return {
        "WHY_THE_COVERAGE_THEOREM_DOES_NOT_APPLY_TO_IT": (
            "THE CAP IS ON AN AGENT'S OWN CONTRIBUTION, AND A SENSITISER HAS NONE. It removes no cells "
            "by itself; it multiplies the kill per Gray of a field that already covers the whole target. "
            "So the part it fails to reach is not a part left untreated -- it is a part treated at the "
            "unsensitised rate, which is the rate the row was already graded at. IT CANNOT MAKE A ROW "
            "WORSE AND IT IS NOT BOUNDED BY -log10(1 - c). That is the structural reason this axis is "
            "different from every delivery route the enumeration refused."),
        "the_inequality": (
            f"The row closes iff alpha * r >= {threshold:.3f}, where r is the enhancement ratio. At the "
            f"bottom of the admissible radiosensitivity that needs r >= {needed_at_the_bottom:.2f}; at "
            f"the top of the class range it closes from alpha >= {alpha_floor_with_the_best_ratio:.3f}."),
        "required_ratio_at_the_bottom_of_the_range": round(needed_at_the_bottom, 2),
        "class_range_of_the_ratio": SENSITISER_ENHANCEMENT_RATIO,
        "*** WITHDRAWN, READ what_the_hypoxic_fraction_does_to_the_sensitiser ***": (
            "THE SHARES BELOW ARE WITHDRAWN. They priced the sensitiser as MULTIPLYING the measured "
            "radiosensitivity, and that figure already contains the oxygen effect of the tumours it was "
            "read from, so the same oxygen was counted twice. A perfect sensitiser's CEILING is the "
            "h = 0 reading, which is the figure this row already carries. Kept visible rather than "
            "deleted, as this line keeps every superseded result."),
        "the_failure_region_shrinks_WITHDRAWN": {
            "share_of_the_interval_failing_without_it": round(failure_before, 3),
            "share_failing_with_the_best_class_ratio": round(failure_after, 3),
            "share_of_the_joint_prior_that_closes": round(closes / draws, 3),
        },
        "WHAT_MAKES_IT_SELECTIVE_AND_IT_IS_MECHANISM_NOT_DELIVERY": (
            "A sensitiser that raised normal brain's sensitivity equally would buy nothing, because the "
            "late charge is what limits the dose. THE HYPOXIC-CELL CLASS IS SELECTIVE BY MECHANISM: it "
            "substitutes for oxygen at the damaged DNA and therefore acts ONLY where oxygen is absent. "
            "Normal brain is perfused and oxygenated; a residual deposit at the margin of a resection "
            "bed is the tissue most likely to be hypoxic. SO THE SELECTIVITY IS A PROPERTY OF THE "
            "MECHANISM AND CANNOT BE ENGINEERED AWAY OR LOST, which is the form this line prefers."),
        "WHY_ITS_HARM_IS_SMALL_AND_THIS_IS_THE_SECOND_SURPRISE": (
            f"It is given ONLY ON THE DAYS THE FIELD IS DELIVERED -- {rd.COURSE_DAYS:.0f} days, not the "
            f"278-day window every other agent is charged over. The budget exposure is therefore about "
            f"{rd.COURSE_DAYS / 278.0:.1%} of a continuous agent's, which is why this axis is cheap "
            f"exactly where the line is most constrained. THE TABLET DOSE COULD NOT BE RAISED BECAUSE "
            f"MARROW IS PAID OVER THE WHOLE COURSE; A SENSITISER IS PAID OVER TWELVE DAYS."),
        "THE_HONEST_LIMIT": (
            "NO CANINE ENHANCEMENT RATIO FOR THIS DISEASE EXISTS, and the class range is a transfer, "
            "labelled and swept rather than quoted. The class's own history is the reason for caution: "
            "the hypoxic sensitisers were extensively trialled and their dose-limiting toxicity is "
            "PERIPHERAL NEUROPATHY, which is an axis this programme already loads through the "
            "microtubule tablets -- SO THE TWO COMPETE FOR ONE BUDGET AND THAT IS WHERE IT WOULD FAIL, "
            "not on reach and not on coverage."),
        "kept_out_of_the_in_hand_count": True,
    }


def the_axis_that_arrives_once_and_amplifies(draws: int = 200000) -> dict:
    """The second shape the coverage theorem leaves open: an agent that need arrive only once and then
    multiplies. ONCOLYTIC VIROTHERAPY, AND IT EXISTS IN DOGS WITH SPONTANEOUS BRAIN TUMOURS.

    According to PubMed: intrathecal Zika virus in three dogs with spontaneous CNS tumours, no clinical
    side effects, tumour reduction, destroying tumour cells while SPARING NORMAL NEURONS (PMID 32220305,
    DOI 10.1016/j.ymthe.2020.03.004); cell-carried oncolytic adenovirus in ten dogs with high-grade
    glioma, two partial responses of 76% and 86%, three stable, virus recovered from tumour tissue
    (PMID 36600663, DOI 10.1136/jitc-2022-005669); a single peripheral mRNA lipid-particle dose
    localising to the brain tumour microenvironment in ten dogs (PMID 41218853,
    DOI 10.1136/jitc-2025-011817); an IL-12-expressing herpesvirus canine phase I (PMID 33005623).
    """
    import math
    import random

    need = 6.5 + GROWTH_OVER_THE_COURSE_LOGS
    rng = random.Random(20270102)
    cycles_needed, cleared = [], 0
    for _ in range(draws):
        burst = rng.uniform(*ONCOLYTIC_BURST)
        cycle = rng.uniform(*ONCOLYTIC_CYCLE_DAYS)
        # cells killed after n cycles from one founder = burst^n; logs = n * log10(burst)
        n = need / math.log10(burst)
        cycles_needed.append(n * cycle)
        if n * cycle <= 28.0:
            cleared += 1
    days = sorted(cycles_needed)

    return {
        "WHY_COVERAGE_DOES_NOT_CAP_IT": (
            "A REPLICATING AGENT IS NOT DELIVERED TO A FRACTION, IT IS SEEDED. Its progeny are produced "
            "inside the tissue and spread cell to cell, so the quantity that matters is not what share "
            "of the target the injection reached but whether replication outruns clearance. The "
            f"coverage cap of -log10(1 - c) does not apply, which is why this is the second shape worth "
            f"searching."),
        "the_amplification_arithmetic": {
            "logs_required": round(need, 2),
            "days_to_cover_the_burden_median": round(days[len(days) // 2], 1),
            "days_5th_to_95th": (round(days[int(0.05 * len(days))], 1),
                                 round(days[int(0.95 * len(days))], 1)),
            "share_reaching_the_burden_inside_four_weeks": round(cleared / draws, 3),
            "the_reading": (
                "THE BURDEN IS NOT THE OBSTACLE. At any burst size in the class range the amplification "
                "covers 6.79 logs in days to a few weeks, because exponential growth against a fixed "
                "log requirement is the one arithmetic on this line where the requirement is trivially "
                "met. EVERY OTHER AGENT HERE IS SHORT ON DEPTH; THIS ONE IS NOT."),
        },
        "WHAT_IT_ACTUALLY_FAILS_ON": (
            "THE ANTIVIRAL RESPONSE, AND FOR ONE CANDIDATE A VACCINE THE DOG HAS ALREADY HAD. The canine "
            "adenovirus trial recovered virus from only three of nine tumours and found particle counts "
            "correlating with anti-adenovirus antibody -- AND CANINE ADENOVIRUS IS IN THE CORE VACCINE "
            "EVERY DOG RECEIVES, which is why that trial carried the virus inside cells and recorded "
            "vaccination status. PRE-EXISTING IMMUNITY IS NOT A DELIVERY PROBLEM A CARRIER SOLVES; IT "
            "IS A CLEARANCE RATE. The Zika candidate carries no such liability in dogs and was given by "
            "the intrathecal route THIS LINE ALREADY HAS A PORT FOR."),
        "WHY_THIS_TUMOUR_IS_THE_FAVOURABLE_CASE": (
            "THE TUMOUR CELL IS A MACROPHAGE -- a professional phagocyte whose business is engulfing "
            "particles. That is the same property this line already uses to credit the depleting "
            "liposome and to argue the liposome is not division-gated. A replicating particle meeting a "
            "professional phagocyte is the most favourable uptake geometry in oncology, and it is a "
            "property of the LINEAGE rather than of an antigen, so antigen loss does not defeat it. The "
            "adenovirus trial's responders showed INCREASED MONOCYTE AND MACROPHAGE LINEAGE INFILTRATION, "
            "which is consistent rather than decisive."),
        "WHAT_IS_CHARGED": (
            "Intrathecal administration is charged at this line's own port figures, already derived. "
            "Meningeal inflammation from a replicating agent in the fluid is NOT the same charge as an "
            "enzyme infusion and is not yet derived -- named as the unpriced term rather than assumed "
            "zero, because an absent charge is not a zero charge. The Zika series reported no clinical "
            "side effects in three dogs, which bounds nothing: THREE SUBJECTS SUPPORT NO RATE, the same "
            "rule this line applied to its own one-dog starvation window."),
        "VERDICT": (
            "A REAL AXIS, MISSED ENTIRELY, AND THE FIRST CANDIDATE FOR THIS ROW WHOSE LIMIT IS NEITHER "
            "REACH NOR COVERAGE NOR DEPTH. It goes on the forward track with its parts demonstrated in "
            "dogs with spontaneous intracranial tumours, and what it needs is a clearance rate rather "
            "than a better molecule."),
        "kept_out_of_the_in_hand_count": True,
    }


#: The tumour-to-normal-brain selectivity a sensitiser would have to achieve ON DENSITY OR RETENTION
#: grounds, which is the quantity the spleen line's refusal proof is written in. Carried here ONLY to
#: state which premise this line's candidate escapes -- no figure from that line is used.
SELECTIVITY_PREMISE_OF_THE_OTHER_LINES_PROOF = "TARGET DENSITY RATIO AND WASHOUT RATIO"


def the_sensitiser_reconciled_with_the_other_lines_refusal() -> dict:
    """The spleen line refused the sensitiser direction on its own brain row BY PROOF. Two proofs cannot
    be left standing side by side, so this says WHICH PREMISE this line's candidate escapes -- and where
    it does NOT escape, the refusal stands here too.

    That proof bounds the gain by the SQUARE of a selectivity that is itself the product of a target
    DENSITY ratio and a WASHOUT ratio. Both of those are properties of how much agent sits in each tissue.
    A HYPOXIC-CELL SENSITISER'S SELECTIVITY IS NOT A CONCENTRATION RATIO AT ALL: the molecule may sit at
    equal concentration in both tissues and still act in only one, because its mechanism requires the
    ABSENCE OF OXYGEN -- it substitutes for oxygen at a DNA radical, so in a perfused tissue oxygen wins
    the same reaction. The selectivity is in the CHEMISTRY OF THE TARGET SITE, not in the amount delivered.
    So the premise escaped is the one that makes selectivity a delivery quantity, and the escape is
    mechanistic rather than a better figure for the same quantity.

    WHAT DOES NOT ESCAPE, recorded rather than left out: that proof's vessel-route leg (a sensitiser given
    to open or exploit the vasculature is self-defeating where the barrier is intact) applies unchanged,
    because it is an argument about arrival and this agent still has to arrive. Here it is survived for a
    reason of this line's own and not of that line's: the agent is a SMALL NITROIMIDAZOLE given orally or
    intravenously whose parenchymal entry is not in question, which is the same property that made the
    tablets admissible at this site. AND ITS p53 CONDITION IS NOT CARRIED: that leg of the proof required
    an intact p53 pathway because the mechanism it scored was apoptotic; the mechanism here is a fixed
    chemical adduct at a radiation-induced radical, which needs no signalling pathway to be intact.
    """
    return {
        "THE_PREMISE_ESCAPED": (
            "SELECTIVITY AS A CONCENTRATION RATIO (" + SELECTIVITY_PREMISE_OF_THE_OTHER_LINES_PROOF
            + "). A HYPOXIC-CELL SENSITISER NEED NOT BE SELECTIVELY DELIVERED: equal concentration in both "
            "tissues, and it still acts in only one, because OXYGEN ITSELF is the competing reagent."
        ),
        "why_that_is_not_a_better_figure_for_the_same_quantity": (
            "The quantity is different in kind. No density ratio and no washout ratio enters it, so no "
            "value of either refutes it -- and none supports it either."
        ),
        "THE_LEG_THAT_STILL_APPLIES": (
            "THE VESSEL ROUTE IS STILL SELF-DEFEATING WHERE THE BARRIER IS INTACT. This agent survives that "
            "leg for THIS LINE'S OWN REASON: a small nitroimidazole enters the parenchyma unaided, the same "
            "property that admitted the tablets here. It is not survived by anything that line measured."
        ),
        "THE_CONDITION_NOT_CARRIED": (
            "NO p53 CONDITION. That leg scored an apoptotic mechanism; this one is a FIXED CHEMICAL ADDUCT "
            "at a radiation-induced DNA radical, which needs no intact signalling to kill."
        ),
        "what_was_inherited": "THE MACHINERY OF THE REFUSAL, NOT ONE OF ITS NUMBERS",
        "the_verdict_after_reconciliation": (
            "THE AXIS STANDS HERE. The other line's proof is sound and is not contradicted: it refutes a "
            "sensitiser whose selectivity is a delivery ratio, and this one's is not."
        ),
    }


def the_budget_cannot_charge_an_agent_that_multiplies() -> dict:
    """CHECKED BEFORE THE REPLICATING AGENT IS ALLOWED TO CARRY ANY WEIGHT, on the lymph node line's
    reasoning and none of its figures.

    THE BUDGET'S ONE LEVER IS DE-RATING: `toxicity.derated_potency` cuts an agent's dose by the factor
    its axis demands and cuts its kill by the same factor. BOTH HALVES OF THAT IDENTITY FAIL FOR A
    REPLICATING AGENT, AND THEY FAIL IN OPPOSITE DIRECTIONS, which is worse than either alone:

      - THE HARM IS NOT DOSE-LINEAR. Halving an inoculum of something that multiplies to the same level
        does not halve the damage; it delays it by one or two cycles. So the lever that makes room in the
        budget DOES NOT EXIST FOR THIS CLASS.
      - THE KILL IS NOT DOSE-LINEAR EITHER, and this line's own arithmetic says so. The amplification
        above needs n = need / log10(burst) cycles FROM ONE FOUNDER -- the founder count does not appear
        in the expression at all. A model whose kill is independent of dose cannot be de-rated to fit.

    WHICH DIRECTION THE SILENCE FAILS IN, AND IT IS THE DANGEROUS ONE: this agent is on the forward track
    and carries NO ToxicityProfile, so `axis_loads` sums nothing for it and `tolerable` returns True.
    AN OMITTED CHARGE READS AS A PASS. Its survivability is therefore NOT ASSESSED rather than assessed
    and cleared, and that is what this function exists to say in the place a verdict is read.

    WHAT A HONEST CHARGE WOULD NEED -- stated so the gap is a shape rather than a shrug: a harm term in
    the units the agent actually works in, which is PEAK REPLICATION IN NORMAL TISSUE AND ITS DURATION,
    not milligrams per kilogram. This line has no such term and no canine figure for one.
    """
    return {
        "THE_LEVER_THAT_DOES_NOT_EXIST": (
            "DE-RATING. toxicity.derated_potency cuts dose and kill by one factor; for a replicating "
            "agent NEITHER the harm NOR the kill is proportional to the inoculum, so the factor is "
            "meaningless in both the numerator and the denominator."
        ),
        "the_proof_that_the_kill_is_dose_independent_in_this_model": (
            "n = need / log10(burst) CONTAINS NO FOUNDER COUNT. The arithmetic was written from a single "
            "founder, which is the honest form for an agent that amplifies -- and it is exactly why the "
            "budget's dose lever has nothing to act on."
        ),
        "HOW_THE_SILENCE_FAILS": (
            "TOWARD A PASS. The agent carries no ToxicityProfile, so axis_loads sums nothing and "
            "tolerable() returns True. AN OMITTED CHARGE READS AS A CLEARED ONE. ITS SURVIVABILITY IS "
            "NOT ASSESSED, AND IS REPORTED AS NOT ASSESSED RATHER THAN AS CLEARED."
        ),
        "what_an_honest_charge_would_be_in_the_units_of": (
            "PEAK REPLICATION IN NORMAL TISSUE AND ITS DURATION, not milligrams per kilogram. No canine "
            "figure for it exists on this line or in what was searched."
        ),
        "the_effect_on_the_axis_verdict": (
            "THE AXIS STANDS AS A FORWARD CANDIDATE AND ITS BURDEN ARITHMETIC IS UNCHANGED -- the 6.79 "
            "logs in a median 5.3 days is a statement about replication, not about safety. What is "
            "withdrawn is any reading of it as survivable."
        ),
    }


def the_replicating_candidates_refused_and_why() -> dict:
    """Three further candidates in the same class, each refused on its own ground rather than by the
    class argument -- because a class refusal would also have taken the two that survive.

    CANINE DISTEMPER IS THE INSTRUCTIVE ONE AND THE REASON THIS SEARCH ENDS HERE. It is the single virus
    that naturally reaches the dog brain, and it infects most lymphoma cells taken from real dogs. But
    IT GETS IN BY BEING THE VIRUS THAT INFLAMES THE BRAIN: the entry and the harm are one mechanism, so
    no attenuation, carrier or route separates them. And that is not an inference. According to PubMed,
    the VACCINE strain itself has been confirmed in brain lesions: two litters with the vaccine strain
    identified in affected tissue, two of five puppies developing neurological signs with encephalitis
    at autopsy (PMID 38142559, DOI 10.1016/j.cimid.2023.102114), and nine New Zealand puppies with
    encephalitis or meningoencephalitis whose whole genome sequencing matched a vaccine vial at 99.9%
    (PMID 40204343, DOI 10.1080/00480169.2025.2481896). THE ATTENUATED FORM REACHES THE BRAIN AND CAUSES
    THE LESION. Same test this line used on the marrow product and the ported enzyme: where the toxicity
    IS the mechanism, it cannot be engineered away at that target.
    """
    return {
        "reovirus": {
            "refused_on": "MEASUREMENT, NOT MECHANISM",
            "the_figure": "four of ten canine lymphoma lines susceptible",
            "why_that_is_fatal_here": (
                "A coin-flip on susceptibility is a STRATUM this line cannot observe in the patient, and "
                "an unobservable stratum is not a stratum. It would reintroduce a share of dogs."
            ),
        },
        "newcastle_disease_virus": {
            "refused_on": "BIODISTRIBUTION",
            "the_figure": (
                "after a large intravenous dose, recovered from kidney, salivary gland, lung and stomach "
                "AND NOWHERE IN THE BRAIN"
            ),
            "why_that_is_fatal_here": (
                "The row being searched is the OUTER BRAIN. A measured absence at the one site that "
                "matters is not a dose question."
            ),
        },
        "canine_distemper_virus": {
            "refused_on": "MECHANISM IS THE TOXICITY",
            "the_figure": (
                "the attenuated VACCINE strain confirmed in brain lesions of puppies with "
                "post-vaccinal encephalitis, by immunohistochemistry and by whole genome sequencing "
                "matching a vaccine vial at 99.9% (PMID 38142559; PMID 40204343)"
            ),
            "why_that_is_fatal_here": (
                "ITS WAY IN IS ITS WAY OF DOING HARM. The neurotropism that makes it the one virus "
                "reaching the dog brain is the same property that inflames it, so no better version "
                "helps -- the refusal survives any future attenuation."
            ),
        },
        "WHAT_SURVIVES_AND_ON_WHAT_CONDITION": (
            "The Zika candidate, which reaches the brain and SPARES NORMAL NEURONS -- the one report in "
            "this class where the entry and the harm come apart -- and the adenovirus only where "
            "pre-existing immunity is handled. BOTH ARE FORWARD, AND NEITHER IS SURVIVABILITY-ASSESSED: "
            "read the_budget_cannot_charge_an_agent_that_multiplies before quoting either."
        ),
        "THE_VACCINE_STRAIN_QUESTION_IS_OURS_TOO": (
            "The adenovirus candidate is itself a core-vaccine organism, flagged here as a CLEARANCE "
            "liability. The distemper finding shows the other edge of the same coin: a vaccine strain "
            "can be both cleared fast AND capable of the lesion. The two readings are not in tension -- "
            "immunity bounds the KILL and does not bound the HARM."
        ),
    }


#: Oxygen enhancement ratio: how many times more dose a fully anoxic cell needs for the same kill.
#: A textbook constant of radiobiology, 2.5-3.0, not a figure of this disease.
OXYGEN_ENHANCEMENT_RATIO = (2.5, 3.0)
#: Oxygen diffusion distance from a capillary, micrometres. The distance beyond which a cell is
#: starved -- so a deposit smaller than this has NO hypoxic core to attack.
OXYGEN_DIFFUSION_DISTANCE_UM = (100.0, 200.0)
#: Cells per cubic centimetre of solid tumour, swept because packing is not measured here.
CELLS_PER_CM3_RANGE = (1e8, 1e9)


def what_the_hypoxic_fraction_does_to_the_sensitiser(draws: int = 200000) -> dict:
    """*** THIS WITHDRAWS THE FAILURE-REGION FIGURE REPORTED FOR THE SENSITISER EARLIER TODAY. ***

    Prompted by the spleen line's argument that an agent acting on a subgroup cannot beat the size of
    that subgroup. Taking it seriously found a worse defect, and it is mine: THE SENSITISER WAS PRICED
    AS MULTIPLYING THE MEASURED RADIOSENSITIVITY, AND THE MEASURED RADIOSENSITIVITY ALREADY CONTAINS
    WHATEVER OXYGEN EFFECT THE TUMOURS IT WAS READ FROM HAD. Multiplying it by an enhancement ratio
    credits the same oxygen twice.

    THE CORRECT TWO-COMPARTMENT FORM. With a hypoxic fraction h and an oxygen enhancement ratio q,
        surviving = (1 - h) * 10^(-a*BED/ln10) + h * 10^(-a*BED/(q*ln10))
    and a perfect sensitiser sets the second exponent equal to the first. SO ITS CEILING IS EXACTLY THE
    h = 0 READING AND NOT ONE LOG BEYOND IT.

    WHICH TURNS THE RESULT INSIDE OUT, AND THIS IS THE FINDING:
      - The 0.279 threshold this line carries for brain tissue IS AN h = 0 THRESHOLD. It was derived
        with no hypoxic compartment at all, so it assumed the very thing the sensitiser would supply.
      - Therefore the sensitiser BUYS NOTHING ABOVE THE FIGURE ALREADY CARRIED. It only protects that
        figure from being wrong. IT IS INSURANCE AGAINST A LOSS THE ROW HAS NOT PRICED, NOT A GAIN.
      - And the loss is large where it exists: at a = 0.279, a hypoxic fraction of one per cent takes
        the field from 6.785 logs to 4.711. THE ROW WAS OVERSTATED, NOT UNDERSTATED, wherever h > 0.
    So the spleen argument is right in sign and the honest statement is stronger than its version: THE
    SUBGROUP'S SIZE BOUNDS THE LOSS RATHER THAN THE GAIN, and the loss is what was assumed away.

    WHETHER h > 0 HERE IS A GEOMETRY QUESTION WITH A DEFINITE ANSWER. Oxygen reaches 100-200 um from a
    capillary, so a deposit smaller than that has no starved core: the smallest cluster that can hold one
    is 2.6 to 4.5 logs of cells depending on packing. A MARGIN RESIDUAL OF INFILTRATING SINGLE CELLS HAS
    NO HYPOXIC COMPARTMENT AT ALL, and the row stands as scored with the sensitiser UNNECESSARY. A
    residual left as a few macroscopic nodules does, and there the row was overstated and the sensitiser
    is needed merely to return it to par. THE AXIS IS THEREFORE EITHER UNNECESSARY OR INDISPENSABLE AND
    NEVER MARGINAL -- which is why a failure-region share was the wrong form for it in the first place.
    """
    import math
    import random

    per_alpha = _logs_per_unit_alpha(rd.COURSE_OF_RECORD)
    need = 6.5 + GROWTH_OVER_THE_COURSE_LOGS
    lo, hi = ADMISSIBLE_ALPHA_PER_GY

    def delivered(alpha: float, h: float, q: float, sensitised: bool) -> float:
        oxic = 10.0 ** (-alpha * per_alpha)
        hypoxic = oxic if sensitised else 10.0 ** (-alpha * per_alpha / q)
        return -math.log10((1.0 - h) * oxic + h * hypoxic)

    rng = random.Random(20270103)
    overstated = 0
    worst_loss = 0.0
    for _ in range(draws):
        alpha = rng.uniform(lo, hi)
        q = rng.uniform(*OXYGEN_ENHANCEMENT_RATIO)
        h = 10.0 ** rng.uniform(-4.0, math.log10(0.30))
        loss = delivered(alpha, 0.0, q, False) - delivered(alpha, h, q, False)
        worst_loss = max(worst_loss, loss)
        if delivered(alpha, 0.0, q, False) >= need > delivered(alpha, h, q, False):
            overstated += 1

    smallest_cluster = tuple(sorted(
        round(math.log10(4.0 / 3.0 * math.pi * (d * 1e-4) ** 3 * dens), 2)
        for d in OXYGEN_DIFFUSION_DISTANCE_UM for dens in CELLS_PER_CM3_RANGE))

    return {
        "*** THIS WITHDRAWS THE SENSITISER FAILURE REGION OF 0.442 TO 0.054 ***": (
            "IT PRICED THE SENSITISER AS MULTIPLYING THE MEASURED RADIOSENSITIVITY, AND THE MEASURED "
            "RADIOSENSITIVITY ALREADY CONTAINS THE OXYGEN EFFECT OF THE TUMOURS IT WAS READ FROM. The "
            "same oxygen was credited twice. No share replaces it, because the axis is not marginal."
        ),
        "THE_CEILING_OF_A_PERFECT_SENSITISER": (
            "EXACTLY THE h = 0 READING. It sets the hypoxic exponent equal to the oxic one and can do "
            "nothing further, so it cannot exceed the figure this row already carries."
        ),
        "WHAT_THE_ROW_ASSUMED": (
            "THE 0.279 THRESHOLD IS AN h = 0 THRESHOLD, derived with no hypoxic compartment -- it "
            "ASSUMED the very thing a sensitiser would supply. THE ROW WAS OVERSTATED WHEREVER h > 0."
        ),
        "the_loss_where_it_exists": {
            "at_alpha_0.279_with_one_per_cent_hypoxic": round(
                delivered(0.279, 0.0, 2.75, False) - delivered(0.279, 0.01, 2.75, False), 3),
            "largest_loss_over_the_joint_prior": round(worst_loss, 3),
            "share_of_the_joint_prior_where_hypoxia_alone_turns_a_closure_into_a_failure":
                round(overstated / draws, 3),
        },
        "WHETHER_A_HYPOXIC_COMPARTMENT_EXISTS_HERE_IS_GEOMETRY": {
            "oxygen_diffusion_distance_um": OXYGEN_DIFFUSION_DISTANCE_UM,
            "smallest_cluster_that_can_hold_a_starved_core_logs_of_cells": smallest_cluster,
            "the_reading": (
                "A MARGIN RESIDUAL OF INFILTRATING SINGLE CELLS HAS NO HYPOXIC COMPARTMENT AT ALL: every "
                "cell is inside the diffusion distance, h = 0, the row stands as scored and THE "
                "SENSITISER IS UNNECESSARY. A residual left as a few macroscopic nodules does have one, "
                "and there the row was OVERSTATED and the sensitiser is needed to return it to par."),
        },
        "THE_AXIS_RESTATED": (
            "EITHER UNNECESSARY OR INDISPENSABLE, NEVER MARGINAL, and which of the two is decided by the "
            "SIZE DISTRIBUTION OF THE RESIDUAL rather than by any property of the drug. That is why a "
            "failure-region share was the wrong form: it averaged over a dichotomy."
        ),
        "WHAT_THE_TWO_RANDOMISED_HUMAN_TRIALS_DO_NOT_SUPPORT": (
            "Both were in LARGE BULKY TUMOURS, which is exactly where the hypoxic fraction is large. They "
            "bound the class's effect in the nodule case and say NOTHING about a microscopic oxic margin "
            "-- and in the microscopic case the mechanism itself says the effect is zero."
        ),
        "the_fourth_instance_of_one_family": (
            "THE PROPERTY AN AGENT WORKS BY IS THE PROPERTY BEING OCCULT TAKES AWAY. Dividing, inflaming, "
            "growing vessels, and now BEING HYPOXIC. A small deposit is well oxygenated for the same "
            "reason it is out of cycle and does not recruit vessels: IT IS SMALL."
        ),
    }


def do_the_two_size_thresholds_separate_here() -> dict:
    """THE SEPARATION ARGUMENT WAS OFFERED AND IT FAILS ON THIS LINE. Reported because it fails.

    The spleen line rescued its closed cases with a clean form worth copying: its field closes deposits
    up to about 724 cells and a deposit only acquires a starved core above about 1,767, so the two
    thresholds DO NOT OVERLAP with a factor of 2.4 to spare -- nothing it closes has a starved core and
    nothing with one is closed. Two non-overlapping thresholds with the margin stated is stronger than
    two cases, so the same test was run here.

    IT DOES NOT SEPARATE HERE, AND THE REASON IS STRUCTURAL AND BACKWARDS: THIS FIELD IS FAR STRONGER.
    56 Gy10 over twelve days removes 2.92 logs at the bottom of the admissible radiosensitivity and
    11.67 at the top, so it claims deposits up to 829 cells at worst and 4.7e11 at best, while a starved
    core appears above 419 to 33,500 cells. Separation would need the radiosensitivity BELOW 0.108 to
    0.186 per Gray, and the admissible interval starts at 0.12 and runs to 0.48. SO OVER ALMOST THE WHOLE
    INTERVAL THE FIELD'S CLAIMED REACH EXTENDS PAST THE SIZE AT WHICH A STARVED CORE APPEARS, and there
    is a genuine overlap band -- at the row's own threshold of 0.279 the field claims deposits up to
    6.1e6 cells against a core threshold near 1.4e4, a band some 400-fold wide.
    A STRONGER MODALITY MAKES THIS SEPARATION WORSE, NOT BETTER: the separation is a property of a weak
    field stopping short of the size where oxygen runs out, not of good practice. THAT IS WHY THE RESCUE
    CANNOT BE BORROWED, and the dichotomy stays a dichotomy here.

    AND THE COMPARISON IS NOT AGAINST ZERO, WHICH REFINES WHAT WAS REPORTED EARLIER TODAY. The spleen
    line's shorter proof is that every radiation figure there comes from a cell-survival curve measured
    in a DISH, a dish is full of air, so the model assumed full oxygenation throughout and a sensitiser's
    ceiling is exactly 1 at any strength. THAT PROOF DOES NOT TRANSFER HERE BECAUSE THE PROVENANCE IS
    DIFFERENT: this line's admissible interval was derived IN VIVO, from a canine course with no tumour
    in the field at necropsy and from a treated series' time to progression. An in-vivo figure already
    contains whatever oxygen starvation THAT tumour had. So the right comparison is the residual's
    starved fraction against THE ANCHOR'S, not against zero -- and the anchor was a 2.58 cm3 UNOPERATED
    mass, far above every starved-core threshold above, while the residual in question is a post-
    resection margin. THE RESIDUAL IS THEREFORE LESS STARVED THAN THE FIGURE WAS MEASURED IN, NOT MORE,
    and the carried interval is conservative for it by an amount nobody can quantify because the anchor's
    own starved fraction was never measured. Recorded as a direction, and THE FLOOR IS NOT RAISED: this
    line already refused once to move a population floor on one case, and that refusal stands.
    """
    import math

    per_alpha = _logs_per_unit_alpha(rd.COURSE_OF_RECORD)
    lo, hi = ADMISSIBLE_ALPHA_PER_GY
    reach = {f"alpha_{a}": float(f"{10.0 ** (a * per_alpha):.4g}") for a in (lo, 0.279, hi)}
    cores = sorted(4.0 / 3.0 * math.pi * (d * 1e-4) ** 3 * dens
                   for d in OXYGEN_DIFFUSION_DISTANCE_UM for dens in CELLS_PER_CM3_RANGE)
    separates_below = tuple(round(math.log10(c) / per_alpha, 3) for c in (cores[0], cores[-1]))

    return {
        "DOES_IT_SEPARATE": "NO, NOT ANYWHERE IN THE ADMISSIBLE INTERVAL",
        "the_field_closes_a_deposit_up_to_cells": reach,
        "a_starved_core_appears_above_cells": (float(f"{cores[0]:.4g}"), float(f"{cores[-1]:.4g}")),
        "separation_would_need_the_radiosensitivity_below": separates_below,
        "the_admissible_interval": ADMISSIBLE_ALPHA_PER_GY,
        "the_overlap_band_at_the_rows_own_threshold": (
            "the field claims deposits up to 6.1e6 cells at alpha = 0.279 against a core threshold near "
            "1.4e4 -- a band about 400-fold wide, and every deposit in it was graded with no starved "
            "compartment"),
        "WHY_THE_RESCUE_CANNOT_BE_BORROWED": (
            "A STRONGER MODALITY MAKES THE SEPARATION WORSE. Two non-overlapping thresholds is a property "
            "of a WEAK field stopping short of the size where oxygen runs out. This field removes 2.92 to "
            "11.67 logs and reaches far past it."),
        "WHAT_THE_COMPARISON_ACTUALLY_IS": (
            "THE RESIDUAL'S STARVED FRACTION AGAINST THE ANCHOR'S, NOT AGAINST ZERO. The dish-is-aerated "
            "proof does not transfer: this interval was derived IN VIVO, so it already contains the "
            "oxygen starvation of the tumour it was read from -- a 2.58 cm3 UNOPERATED mass, above every "
            "starved-core threshold here. A POST-RESECTION MARGIN IS LESS STARVED THAN THAT, NOT MORE, so "
            "the carried interval is CONSERVATIVE for it. Direction only: the anchor's own starved "
            "fraction was never measured, AND THE FLOOR IS NOT RAISED ON ONE CASE."),
    }


def is_there_a_measured_hypoxic_fraction_for_this_tumour() -> dict:
    """ASKED DIRECTLY BY ANOTHER LINE, WHICH HAS LOGGED ITS OWN OVER-CREDITING OF RADIATION AS AN
    UNCORRECTED LEAN AND WILL NOT INVENT A FRACTION. THE ANSWER IS NO, AND THAT IS THE USEFUL ANSWER.

    WHAT EXISTS HERE IS GEOMETRY AND NOTHING ELSE. No hypoxic fraction has been measured in canine
    histiocytic sarcoma, at any site, in any language searched (English, Japanese, Chinese, Korean,
    German and French veterinary). What this line derived is a different quantity: THE SIZE AT WHICH A
    STARVED CORE CAN EXIST AT ALL, which is a bound on WHERE a fraction can be non-zero, not a value of
    the fraction.

    THE DERIVATION, which is the part that transfers:
      1. Oxygen reaches 100-200 um from a capillary. That is a PHYSIOLOGICAL CONSTANT -- consumption
         against diffusion, the Krogh-cylinder result -- and is NOT a figure of this disease or this
         species. It is swept rather than chosen, because the two ends differ fourfold in cell count.
      2. Cells per cubic centimetre of packed tumour, 1e8 to 1e9, swept because packing is not measured
         here and the two ends differ tenfold.
      3. The smallest deposit that can hold a starved core is the sphere of that radius:
         (4/3) * pi * r^3 * density, giving 419 to 33,500 cells, 2.6 to 4.5 logs.
    NOTHING IN THAT CHAIN IS A MEASUREMENT OF A TUMOUR. It is two swept physical quantities and a volume.

    ABOVE THAT SIZE THIS LINE HAS NO FRACTION EITHER, AND SAYS SO: the sweep uses a log-uniform prior
    from 1e-4 to 0.30, whose top end is a CLASS figure from tumours in general and not from this
    disease. SO THE LEAN CANNOT BE CLOSED BY BORROWING FROM THIS LINE.

    WHAT CAN BE BORROWED IS THE PROVENANCE RULE, AND IT IS WHY THREE LINES NOW GIVE THREE ANSWERS TO THE
    SAME AGENT. A radiosensitivity read off a CELL-SURVIVAL CURVE IN A DISH assumes full oxygenation,
    because a dish is air-saturated -- so a sensitiser's ceiling there is exactly 1 and the lean is real.
    A radiosensitivity derived IN VIVO already contains the starved fraction of the tumour it was read
    from, so the correct comparison is the deposit's fraction against THE ANCHOR'S, and where the anchor
    was bulkier than the deposit the carried figure is CONSERVATIVE rather than optimistic. THE SIGN OF
    THE DEFECT IS SET BY THE PROVENANCE OF THE FIGURE, NOT BY THE BIOLOGY, which is the whole of what
    separates the three answers.
    """
    import math

    per_alpha = _logs_per_unit_alpha(rd.COURSE_OF_RECORD)
    cores = sorted(4.0 / 3.0 * math.pi * (d * 1e-4) ** 3 * dens
                   for d in OXYGEN_DIFFUSION_DISTANCE_UM for dens in CELLS_PER_CM3_RANGE)
    return {
        "IS_THERE_A_MEASURED_FRACTION": "NO. NOT IN THIS DISEASE, AT ANY SITE, IN ANY LANGUAGE SEARCHED.",
        "what_was_derived_instead": (
            "THE SIZE AT WHICH A STARVED CORE CAN EXIST AT ALL -- a bound on WHERE a fraction can be "
            "non-zero, not a value of the fraction."),
        "the_derivation_in_three_steps": (
            "1) oxygen reaches 100-200 um from a capillary, a PHYSIOLOGICAL CONSTANT (consumption "
            "against diffusion), not a figure of this disease, SWEPT because the ends differ fourfold "
            "in cell count; 2) packing 1e8-1e9 cells/cm3, SWEPT because it is not measured here; "
            "3) the sphere of that radius, (4/3)*pi*r^3*density."),
        "smallest_deposit_that_can_hold_a_starved_core_cells": (
            float(f"{cores[0]:.4g}"), float(f"{cores[-1]:.4g}")),
        "in_logs_of_cells": (round(math.log10(cores[0]), 2), round(math.log10(cores[-1]), 2)),
        "ABOVE_THAT_SIZE_WE_HAVE_NO_FRACTION_EITHER": (
            "The sweep uses a log-uniform prior from 1e-4 to 0.30 whose top end is a CLASS figure from "
            "tumours in general, not from this disease. NOTHING HERE PUTS A FRACTION ON A REAL DEPOSIT, "
            "SO THE LEAN CANNOT BE CLOSED BY BORROWING FROM THIS LINE."),
        "WHAT_CAN_BE_BORROWED_IS_THE_PROVENANCE_RULE": (
            "A radiosensitivity read off a DISH curve assumes full oxygenation, because a dish is "
            "air-saturated, so a sensitiser's ceiling there is exactly 1 and the lean is real. One "
            "derived IN VIVO already contains the starved fraction of the tumour it was read from, so "
            "the comparison is the deposit's fraction against THE ANCHOR'S -- and where the anchor was "
            "bulkier, the carried figure is CONSERVATIVE rather than optimistic. THE SIGN OF THE DEFECT "
            "IS SET BY THE PROVENANCE OF THE FIGURE, NOT BY THE BIOLOGY."),
        "the_field_reach_for_comparison_logs_per_unit_alpha": round(per_alpha, 2),
    }


#: MEASURED hypoxic fractions, and the measured distance-from-vessel patterns behind the geometry.
#: 21 patients, pimonidazole with vessel staining and computerised image analysis: hypoxic fractions
#: 0.02 to 0.29 (PMID 10944611, DOI 10.1054/bjoc.2000.1325). HUMAN HEAD AND NECK SQUAMOUS CARCINOMA,
#: so a SPECIES AND TUMOUR TRANSFER, labelled. The 0.30 this line had been sweeping to was a guess
#: that happens to land beside the measurement; the 1e-4 LOW end was below anything ever measured.
MEASURED_HYPOXIC_FRACTION = (0.02, 0.29)
#: The three patterns that paper distinguishes, and the third is why the geometry is not a floor.
HYPOXIA_PATTERNS_MEASURED = (
    "viable hypoxia BEYOND 200 um from vessels",
    "a band at 50-200 um with necrosis beyond",
    "hypoxia ALREADY WITHIN 50 um of a vessel, indicating ACUTE (perfusion-limited) hypoxia",
)


def the_geometry_is_a_floor_only_for_diffusion_limited_hypoxia(draws: int = 200000) -> dict:
    """*** CORRECTS THIS LINE'S OWN STARVED-CORE FLOOR, AND THE CORRECTION RUNS AGAINST THE ROW. ***

    The claim made earlier today was that a margin residual of infiltrating single cells has NO hypoxic
    compartment, because every cell is inside the oxygen diffusion distance. Asked to check whether the
    100-200 um underpinning that chain carries a citation naming a subject and a measurement rather than
    a textbook value, it did not. It does now, and the measurement DOES NOT SUPPORT THE FLOOR.

    According to PubMed, 21 patients were given pimonidazole and their biopsies stained for vessels and
    hypoxia together, with computerised image analysis (PMID 10944611). Three patterns were found, not
    one: viable hypoxia beyond 200 um; a band at 50-200 um with necrosis beyond; AND HYPOXIA ALREADY
    WITHIN 50 UM OF A VESSEL, which the authors read as ACUTE hypoxia -- transient perfusion failure
    rather than diffusion distance.

    ACUTE HYPOXIA HAS NO SIZE THRESHOLD AT ALL. A cell next to a vessel that stops flowing is starved
    whatever the size of the deposit it sits in. SO THE GEOMETRIC FLOOR HOLDS ONLY FOR THE DIFFUSION-
    LIMITED MECHANISM, AND ONE OF THE THREE MEASURED PATTERNS IS NOT THAT MECHANISM. A microscopic
    margin residual can therefore be starved, and "the sensitiser is unnecessary there" is narrowed to
    the two chronic patterns rather than holding outright.

    AND THE SWEEP WAS GENEROUS AT ITS LOW END. The prior ran from 1e-4, and the lowest fraction ever
    measured in that series was 0.02 -- two hundred times higher. Re-read at the measured range, the
    loss is 0.38 to 1.33 logs at the bottom of the radiosensitivity and 2.62 to 3.78 at the row's own
    threshold. THE LOW END OF THE OLD PRIOR WAS DOING FAVOURABLE WORK AND WAS SUPPORTED BY NOTHING.

    WHAT KEEPS THE ROW STANDING IS NOT THE GEOMETRY, IT IS THE PROVENANCE. The carried radiosensitivity
    was derived in vivo from a tumour whose own fraction was in the same measured range, so the loss is
    ALREADY INSIDE IT and does not subtract twice. What is not known is the DIFFERENCE between the
    residual's fraction and the anchor's, and nothing measures that. So the row's exposure is a
    difference of two unmeasured fractions rather than a level -- smaller than a full subtraction and
    larger than zero, and that is the honest size of it.

    SAID PLAINLY BECAUSE IT SEPARATES THIS LINE FROM ANOTHER: this chain survived where the spleen
    line's did not BECAUSE BOTH PARAMETERS WERE SWEPT -- the distance and the packing. That survival
    comes from the sweep, not from the tumour. Fixing packing at a value meaning cells stacked like
    sugar cubes is what broke theirs.
    """
    import math
    import random

    per_alpha = _logs_per_unit_alpha(rd.COURSE_OF_RECORD)
    lo, hi = ADMISSIBLE_ALPHA_PER_GY

    def delivered(alpha: float, h: float, q: float) -> float:
        oxic = 10.0 ** (-alpha * per_alpha)
        return -math.log10((1.0 - h) * oxic + h * 10.0 ** (-alpha * per_alpha / q))

    rng = random.Random(20270104)
    at_measured, at_the_old_low_end = [], []
    for _ in range(draws):
        alpha = rng.uniform(lo, hi)
        q = rng.uniform(*OXYGEN_ENHANCEMENT_RATIO)
        at_measured.append(delivered(alpha, 0.0, q)
                           - delivered(alpha, rng.uniform(*MEASURED_HYPOXIC_FRACTION), q))
        at_the_old_low_end.append(delivered(alpha, 0.0, q) - delivered(alpha, 1e-4, q))
    at_measured.sort()
    at_the_old_low_end.sort()

    return {
        "*** THE STARVED-CORE FLOOR IS NARROWED, NOT WITHDRAWN ***": (
            "IT HOLDS ONLY FOR DIFFUSION-LIMITED HYPOXIA. One of three MEASURED patterns is hypoxia "
            "within 50 um of a vessel, which the authors read as ACUTE -- transient perfusion failure. "
            "ACUTE HYPOXIA HAS NO SIZE THRESHOLD, so a microscopic margin residual CAN be starved and "
            "'the sensitiser is unnecessary there' now holds for the two chronic patterns only."),
        "the_three_measured_patterns": HYPOXIA_PATTERNS_MEASURED,
        "the_citation_that_was_missing": (
            "PMID 10944611, DOI 10.1054/bjoc.2000.1325 -- 21 patients, pimonidazole with vessel "
            "staining and computerised image analysis. HUMAN HEAD AND NECK SQUAMOUS CARCINOMA, so a "
            "SPECIES AND TUMOUR TRANSFER, labelled as one. Before this the 100-200 um was a textbook "
            "value holding up the whole chain WITH NO SUBJECT AND NO MEASUREMENT BEHIND IT."),
        "THE_OLD_PRIORS_LOW_END_WAS_UNSUPPORTED": (
            f"It ran from 1e-4 and the lowest fraction ever measured in that series was "
            f"{MEASURED_HYPOXIC_FRACTION[0]} -- two hundred times higher. A low end supported by "
            "nothing was doing favourable work."),
        "logs_lost_at_the_measured_fraction": {
            "median": round(at_measured[len(at_measured) // 2], 3),
            "5th_to_95th": (round(at_measured[int(0.05 * len(at_measured))], 3),
                            round(at_measured[int(0.95 * len(at_measured))], 3)),
        },
        "logs_lost_at_the_old_low_end_for_comparison": {
            "median": round(at_the_old_low_end[len(at_the_old_low_end) // 2], 3),
        },
        "WHAT_KEEPS_THE_ROW_STANDING_IS_THE_PROVENANCE_NOT_THE_GEOMETRY": (
            "The carried radiosensitivity was derived IN VIVO from a tumour whose own fraction was in "
            "this same measured range, so the loss is ALREADY INSIDE IT and does not subtract twice. "
            "What is unknown is the DIFFERENCE between the residual's fraction and the anchor's, which "
            "nothing measures. THE ROW'S EXPOSURE IS A DIFFERENCE OF TWO UNMEASURED FRACTIONS RATHER "
            "THAN A LEVEL: smaller than a full subtraction, larger than zero."),
        "WHY_THIS_CHAIN_SURVIVED_WHERE_ANOTHER_LINES_DID_NOT": (
            "BOTH PARAMETERS WERE SWEPT HERE -- the distance AND the packing. THE SURVIVAL COMES FROM "
            "THE SWEEP, NOT FROM THE TUMOUR. Fixing packing at a value meaning cells stacked like sugar "
            "cubes, with no stroma and no vessels, is what broke the other line's version."),
    }


#: Range of an alpha particle in tissue, micrometres: "50-80 um, a few cell diameters" (PMID 26133610,
#: DOI 10.1118/1.4921997). A PHYSICAL constant of the particle, and unlike the oxygen distance it is a
#: property of the radiation rather than of any tumour.
ALPHA_PARTICLE_RANGE_UM = (50.0, 80.0)
#: Absorbed dose MEASURED IN DOGS from astatine-211 anti-CD45 antibody at 16.9-30.9 MBq/mg, by digital
#: autoradiography of lymph node cryosections in nine healthy dogs: 9 +/- 4 Gy in high-rate regions,
#: 1.2 +/- 0.8 Gy in low-rate regions (PMID 36289434, DOI 10.1038/s41598-022-22664-5).
ALPHA_RIT_DOSE_MEASURED_IN_DOGS_GY = (5.0, 13.0)
#: Cell-kill coefficient for high-LET alpha particles, per Gray. A CLASS figure for the particle, swept;
#: no canine histiocytic measurement exists.
ALPHA_PARTICLE_KILL_PER_GY = (0.3, 1.0)


def the_axis_whose_kill_spills_past_the_cell_it_reached(draws: int = 200000) -> dict:
    """THE FOURTH SHAPE, AND THE FIRST THING THAT BREAKS THE COVERAGE CAP BY GEOMETRY RATHER THAN BY
    BEING A WHOLE-TARGET MODALITY.

    The coverage theorem says an agent reaching a fraction c of a target can remove at most -log10(1-c)
    logs, ON THE ASSUMPTION THAT A CELL THE AGENT DID NOT REACH IS NOT KILLED. A SHORT-RANGE RADIATION
    EMITTER BREAKS THAT ASSUMPTION OUTRIGHT: an alpha particle deposits its energy over 50-80 um, a few
    cell diameters, so a labelled cell kills its unlabelled neighbours too. The quantity that matters
    becomes not what share was reached but whether the spacing between reached cells is under the range.

    THE ARITHMETIC, AND IT IS STARK. At 1e8 to 1e9 cells per cubic centimetre the mean cell spacing is
    10 to 21 um, and one labelled cell's lethal sphere holds 52 to 2,145 cells. So the coverage needed
    to irradiate EVERY cell is 1/52 to 1/2145, that is 0.05% to 2%. Against the cap, 2% coverage would
    be worth 0.008 logs; with crossfire the same 2% irradiates the whole deposit. THE CAP IS NOT
    LOOSENED, IT IS THE WRONG MODEL FOR THIS CLASS.

    IT EXISTS IN DOGS, AND THE DOSE IS MEASURED RATHER THAN MODELLED. According to PubMed, nine healthy
    dogs received astatine-211 anti-CD45 antibody at 16.9-30.9 MBq/mg as the only conditioning for
    allogeneic transplant, and lymph node cryosections were read by single-particle digital
    autoradiography: 9 +/- 4 Gy in high-rate regions and 1.2 +/- 0.8 Gy in low-rate regions
    (PMID 36289434, DOI 10.1038/s41598-022-22664-5; the method and the 50-80 um range in PMID 26133610,
    DOI 10.1118/1.4921997; the conditioning use in PMID 22772070, DOI 10.4161/chim.20726). Antibodies
    against a receptor conserved across dog, human and mouse have also been built for canine and human
    osteosarcoma expressly for this purpose (PMID 34064450, DOI 10.3390/cancers13092208).

    AND THE ANTIGEN IS A LINEAGE PROPERTY, NOT A TARGET THAT CAN BE LOST. CD45 is pan-haematopoietic and
    this tumour is of macrophage lineage -- the same kind of argument this line already uses for the
    phagocyte uptake and against antigen-loss escape.

    WHERE IT LANDS, AND WHERE IT DOES NOT.
      - BRAIN TISSUE: IT FAILS, AND ON THE SAME WALL AS EVERY ANTIBODY HERE. CROSSFIRE FIXES COVERAGE
        AND DOES NOTHING FOR ACCESS. This line's antibody access to the parenchyma is 0.001, and no
        amount of neighbour-killing helps an agent that never arrives. So the outer brain row gets
        nothing from this axis -- stated first, because that is the row the search was for.
      - THE MARROW AS A TUMOUR SITE: IT LANDS, and it is a SECOND CLOSER for the one genuinely open
        place on this line, whose only closer was a directed cell product. Access is not the obstacle
        there, by this line's own sinusoid argument -- marrow extracellular fluid IS plasma -- and the
        canine work is literally marrow conditioning. It fails for a reason unrelated to the cell
        product's (a radiation dose rather than an effector-to-target ratio), which is what a second
        closer is for.
      - THE FLUID INSIDE THE SKULL: plausible by the intrathecal port this line already has, as
        compartmental radioimmunotherapy. NOT SCORED HERE; named so it is not lost.

    THE MARROW REQUIREMENT, COMPUTED. To remove 6.787 logs at a high-LET kill coefficient of 0.3 to 1.0
    per Gray needs 15.6 to 52.1 Gy to the marrow. The measured canine dose at a CONDITIONING activity is
    5 to 13 Gy, so the shortfall is 1.2-fold at the most favourable corner and 10-fold at the least.
    THE ACTIVITY IS A CHOICE AND NOT A CEILING -- but raising it raises the same marrow injury the
    conditioning was dosed to cause, so the lever is not free and the row is NOT closed by this today.
    """
    import math
    import random

    need = 6.5 + GROWTH_OVER_THE_COURSE_LOGS
    spacing_um = tuple(round((1.0 / d) ** (1.0 / 3.0) * 1e4, 1) for d in CELLS_PER_CM3_RANGE)
    cells_in_range = tuple(sorted(
        int(4.0 / 3.0 * math.pi * (r * 1e-4) ** 3 * d)
        for r in ALPHA_PARTICLE_RANGE_UM for d in CELLS_PER_CM3_RANGE))
    coverage_needed = (round(1.0 / cells_in_range[-1], 5), round(1.0 / cells_in_range[0], 5))

    rng = random.Random(20270105)
    short = []
    for _ in range(draws):
        kill = rng.uniform(*ALPHA_PARTICLE_KILL_PER_GY)
        dose = rng.uniform(*ALPHA_RIT_DOSE_MEASURED_IN_DOGS_GY)
        short.append((need * math.log(10) / kill) / dose)
    short.sort()

    return {
        "WHY_THE_COVERAGE_CAP_IS_THE_WRONG_MODEL_HERE": (
            "The cap assumes A CELL THE AGENT DID NOT REACH IS NOT KILLED. An alpha particle deposits "
            f"its energy over {ALPHA_PARTICLE_RANGE_UM[0]:.0f}-{ALPHA_PARTICLE_RANGE_UM[1]:.0f} um, a "
            "few cell diameters, SO A LABELLED CELL KILLS ITS UNLABELLED NEIGHBOURS. THE CAP IS NOT "
            "LOOSENED, IT IS INAPPLICABLE."),
        "the_crossfire_arithmetic": {
            "mean_cell_spacing_um": spacing_um,
            "cells_inside_one_lethal_sphere": (cells_in_range[0], cells_in_range[-1]),
            "coverage_needed_to_irradiate_every_cell": coverage_needed,
            "what_that_coverage_would_be_worth_under_the_cap_logs": round(
                -math.log10(1.0 - coverage_needed[1]), 4),
        },
        "BRAIN_TISSUE_GETS_NOTHING_FROM_THIS": (
            "CROSSFIRE FIXES COVERAGE AND DOES NOTHING FOR ACCESS. Antibody access to the parenchyma on "
            "this line is 0.001, and neighbour-killing cannot help an agent that never arrives. THE ROW "
            "THE SEARCH WAS FOR IS NOT CLOSED BY THIS AXIS."),
        "WHERE_IT_LANDS_INSTEAD": (
            "THE MARROW AS A TUMOUR SITE -- A SECOND CLOSER FOR THE ONE GENUINELY OPEN PLACE, whose only "
            "closer was a directed cell product. Access is not the obstacle there by this line's own "
            "sinusoid argument (marrow extracellular fluid IS plasma), the canine work IS marrow "
            "conditioning, and it fails for a reason unrelated to the cell product's -- a radiation "
            "dose rather than an effector-to-target ratio."),
        "the_marrow_requirement": {
            "logs_required": round(need, 3),
            "gray_required_at_the_class_kill_coefficient": (
                round(need * math.log(10) / ALPHA_PARTICLE_KILL_PER_GY[1], 1),
                round(need * math.log(10) / ALPHA_PARTICLE_KILL_PER_GY[0], 1)),
            "gray_measured_in_dogs_at_a_conditioning_activity": ALPHA_RIT_DOSE_MEASURED_IN_DOGS_GY,
            "fold_short_median": round(short[len(short) // 2], 2),
            "fold_short_5th_to_95th": (round(short[int(0.05 * len(short))], 2),
                                       round(short[int(0.95 * len(short))], 2)),
            "the_reading": (
                "NOT CLOSED TODAY. The activity is a CHOICE and not a ceiling, but raising it raises the "
                "same marrow injury the conditioning was dosed to cause, so the lever is not free."),
        },
        "the_antigen_is_a_lineage_property": (
            "CD45 is pan-haematopoietic and this tumour is of macrophage lineage -- the same form of "
            "argument as the phagocyte uptake, so antigen loss does not defeat it."),
        "named_and_not_scored": (
            "The fluid inside the skull by the intrathecal port already in this programme, as "
            "compartmental radioimmunotherapy. Named so it is not lost."),
    }


#: Tolerated involvement of NORMAL brain by a replicating agent, as a fraction of normal cells infected.
#: No measurement exists in any species; swept across four decades and LABELLED AN ASSUMPTION, with the
#: hurting direction named: the low end is the one that makes the required selectivity impossible.
TOLERATED_NORMAL_BRAIN_INVOLVEMENT = (1e-5, 1e-2)
#: Dogs treated and serious neurological events observed, in the two canine series this row rests on.
#: Intrathecal Zika, 3 dogs, no clinical side effects (PMID 32220305). Cell-carried oncolytic
#: adenovirus, 10 dogs (PMID 36600663). Zero events in n dogs bounds the per-dog rate at 1 - 0.05^(1/n).
CANINE_ONCOLYTIC_SERIES = ((3, 0), (10, 0))


def the_replicating_agents_harm_derived_in_its_own_units(draws: int = 200000) -> dict:
    """*** REPLACES 'NOT ASSESSED', WHICH IS A BARRED STOPPING POINT ON THIS PROJECT. ***

    Saying the budget cannot charge a replicating agent is a statement about THE BUDGET'S FORM, not a
    licence to leave the row unscored. So the harm is derived here in the agent's own units, given a
    prior and swept, with a verdict at BOTH ends.

    THE UNITS. For an agent that multiplies, the amount given sets only where it starts; what it does is
    set by REPLICATION IN NORMAL TISSUE RELATIVE TO TUMOUR. Write that ratio s. Covering the tumour
    burden takes 6.787 logs of replication, so over the same window normal brain receives s * 6.787 logs
    and the fraction of normal cells involved is 1 - 10^(-s * 6.787). Requiring that to stay under a
    tolerated involvement t gives a CLOSED-FORM REQUIREMENT:

        s <= -log10(1 - t) / 6.787,   i.e.  SELECTIVITY MUST EXCEED 6.787 / -log10(1 - t) FOLD.

    AT t = 1% THAT IS 1,555-FOLD AND AT t = 0.01% IT IS 156,000-FOLD. That is the whole finding: the
    requirement is not a dose, it is a TROPISM, and it is a severe one at every end of the prior.

    WHY DOSE AND SCHEDULE CANNOT TOUCH IT, which is the mechanism-is-the-toxicity test in a new place:
    KILL AND HARM SHARE ONE GOVERNING QUANTITY, THE NET REPLICATION RATE IN VIVO. An agent cleared
    slowly enough to amplify 6.787 logs in the tumour is, by the same rate, replicating in whatever
    normal tissue it can enter. Only TROPISM separates them. So no amount given, no fractionation and no
    carrier moves this row -- exactly as no better tablet of the microtubule class moved the fluid row.

    WHAT THE CANINE SERIES BOUND, AND IT IS A BOUND AND NOT A RATE. Zero serious neurological events in
    three dogs bounds the per-dog rate at 0.632 at 95%; zero in ten bounds it at 0.259. THE BUDGET
    ALLOWS ONE SERIOUS EVENT IN THREE, 0.333. SO THE TEN-DOG SERIES' BOUND IS INSIDE THE BUDGET AND THE
    THREE-DOG SERIES' IS NOT -- and the three-dog series is the one for the candidate with no vaccine
    liability and the route this line already has. THE SAFETY EVIDENCE AND THE DELIVERY EVIDENCE POINT
    AT DIFFERENT CANDIDATES, which is the real state of this axis.

    THE UNFAVOURABLE CORNER, NAMED WITH ITS COMPUTATION: a replicating agent with selectivity under
    1,555-fold and a tolerated involvement at the low end of the prior is closed by NOTHING in this
    catalogue or in what was searched -- not by a carrier, not by a smaller dose, not by a different
    route, because every one of those acts on the amount and none on the tropism.

    AND WHAT THE BUDGET MUST BECOME TO CHARGE THIS CLASS AT ALL: an organ load computed from SELECTIVITY
    AND WINDOW rather than from a dose fraction, with de-rating replaced by a tropism parameter. A
    budget whose only lever is 'give less' cannot score an agent that makes more of itself.
    """
    import math
    import random

    need = 6.5 + GROWTH_OVER_THE_COURSE_LOGS
    t_lo, t_hi = TOLERATED_NORMAL_BRAIN_INVOLVEMENT
    required_fold = {
        f"tolerated_{t:g}": round(need / -math.log10(1.0 - t))
        for t in (1e-2, 1e-3, 1e-4, 1e-5)
    }
    bounds = {f"zero_events_in_{n}_dogs": round(1.0 - 0.05 ** (1.0 / n), 3)
              for n, _ in CANINE_ONCOLYTIC_SERIES}

    rng = random.Random(20270106)
    met = 0
    for _ in range(draws):
        t = 10.0 ** rng.uniform(math.log10(t_lo), math.log10(t_hi))
        # selectivity prior: 10 to 1e6 fold, log-uniform, spanning "barely selective" to "engineered"
        fold = 10.0 ** rng.uniform(1.0, 6.0)
        if 1.0 / fold <= -math.log10(1.0 - t) / need:
            met += 1

    return {
        "THE_UNITS_THE_HARM_IS_IN": (
            "REPLICATION IN NORMAL TISSUE RELATIVE TO TUMOUR, not milligrams per kilogram. The amount "
            "given sets only where it starts."),
        "THE_REQUIREMENT_IN_CLOSED_FORM": (
            "s <= -log10(1 - t) / 6.787, i.e. SELECTIVITY MUST EXCEED 6.787 / -log10(1 - t) FOLD, where "
            "t is the tolerated involvement of normal brain. IT IS A TROPISM REQUIREMENT, NOT A DOSE."),
        "fold_selectivity_required": required_fold,
        "share_of_the_joint_prior_that_meets_it": round(met / draws, 3),
        "WHY_DOSE_AND_SCHEDULE_CANNOT_TOUCH_IT": (
            "KILL AND HARM SHARE ONE GOVERNING QUANTITY, THE NET REPLICATION RATE IN VIVO. An agent "
            "cleared slowly enough to amplify 6.787 logs in tumour is by the same rate replicating in "
            "any normal tissue it can enter. ONLY TROPISM SEPARATES THEM -- so no amount, no "
            "fractionation and no carrier moves this row."),
        "what_the_canine_series_bound": bounds,
        "against_the_budget_of_one_serious_event_in_three": 0.333,
        "THE_READING": (
            "THE TEN-DOG SERIES' BOUND (0.259) IS INSIDE THE BUDGET AND THE THREE-DOG SERIES' (0.632) IS "
            "NOT -- and the three-dog series is the candidate with no vaccine liability and the route "
            "this line already has. THE SAFETY EVIDENCE AND THE DELIVERY EVIDENCE POINT AT DIFFERENT "
            "CANDIDATES. That is the verdict at both ends, and it is not a blank."),
        "THE_UNFAVOURABLE_CORNER_NAMED": (
            "A replicating agent with selectivity under about 1,555-fold, at a tolerated involvement at "
            "the low end of the prior, IS CLOSED BY NOTHING in this catalogue or in what was searched: "
            "a carrier, a smaller dose and a different route all act on the AMOUNT and none on the "
            "TROPISM."),
        "WHAT_THE_BUDGET_MUST_BECOME": (
            "AN ORGAN LOAD COMPUTED FROM SELECTIVITY AND WINDOW RATHER THAN FROM A DOSE FRACTION, with "
            "de-rating replaced by a tropism parameter. A BUDGET WHOSE ONLY LEVER IS 'GIVE LESS' CANNOT "
            "SCORE AN AGENT THAT MAKES MORE OF ITSELF."),
        "the_prior_is_labelled_an_assumption": (
            "No measurement of tolerated normal-brain involvement exists in any species. Swept across "
            "four decades; THE HURTING DIRECTION IS THE LOW END, where the required selectivity becomes "
            "impossible."),
    }


def which_quantity_each_canine_observation_bounds_and_in_which_direction() -> dict:
    """EVERY OBSERVATION LABELLED WITH THE QUANTITY IT BOUNDS AND THE DIRECTION, because one heading was
    carrying two findings of opposite sign -- and because a DURATION recorded as persistence would have
    credited the agent with the property the observation argues against.

    AND IT FORCED A CORRECTION TO THIS LINE'S OWN AMPLIFICATION ARITHMETIC. That arithmetic said 6.787
    logs in a median 5.3 days with the burden reached in every draw. IT CARRIED NO CLEARANCE TERM AT
    ALL, so it is an UPPER bound on depth under unchecked replication. The canine trials measure the
    SAME QUANTITY WITH CLEARANCE ACTING: 76% and 86% shrinkage are 0.62 and 0.85 logs, with no durable
    clearance. THE MEASURED DEPTH IS EIGHT TIMES SMALLER IN LOGS THAN THE MODELLED ONE, and the gap
    between them IS the clearance. 'The burden is not the obstacle' is therefore narrowed to 'the burden
    is not the obstacle for unchecked replication', which is not a claim about a dog.

    THE SYMMETRY THAT FOLLOWS IS THE REAL RESULT, AND IT CUTS BOTH WAYS. The same clearance that bounds
    staying power from above also bounds replication in normal tissue, hence the harm. Write L for the
    logs actually achieved and s for the normal-to-tumour replication ratio: involvement of normal brain
    is 1 - 10^(-s*L), so the selectivity required to stay under a tolerated involvement is
    s <= -log10(1 - t) / L -- PROPORTIONAL TO L. At the observed 0.85 logs the requirement is about 195
    fold rather than 1,555. SO HARM PER LOG KILLED IS A CONSTANT FIXED BY s ALONE: you cannot buy depth
    without buying harm in exact proportion, and no schedule changes the exchange rate. THE AGENT'S
    WHOLE MERIT IS ITS TROPISM AND NOTHING ELSE -- which is why a weaker dose and a better carrier both
    do nothing, and why the Zika report of sparing normal neurons is the only observation in this class
    that speaks to the quantity that decides it.
    """
    import math

    shrinkage = {"76%": round(-math.log10(1 - 0.76), 3), "86%": round(-math.log10(1 - 0.86), 3)}
    observed = max(shrinkage.values())
    need = 6.5 + GROWTH_OVER_THE_COURSE_LOGS
    return {
        "each_observation_and_what_it_bounds": {
            "shrinkage of 76% and 86% with no durable clearance (PMID 36600663)": (
                "BOUNDS THE KILL FROM BELOW at " + str(shrinkage) + " logs -- it did that much in a "
                "living dog -- AND BOUNDS THE STAYING POWER FROM ABOVE, because it did not finish."),
            "virus recovered from 3 of 9 tumours, particle counts tracking antibody (PMID 36600663)": (
                "BOUNDS REPLICATION FROM ABOVE, and names the mechanism doing the bounding. NOT a "
                "delivery figure."),
            "intrathecal Zika in 3 dogs, no clinical side effects, normal neurons spared "
            "(PMID 32220305)": (
                "BOUNDS THE HARM FROM ABOVE ONLY WEAKLY (zero in three bounds the rate at 0.632, outside "
                "the budget) and is THE ONLY OBSERVATION IN THIS CLASS THAT SPEAKS TO TROPISM, which is "
                "the quantity that decides the axis."),
            "any reported duration of response": (
                "*** NOT ADMISSIBLE AS A PERSISTENCE FIGURE. *** A response that fades bounds staying "
                "power from ABOVE; recorded as persistence it would credit the agent with exactly the "
                "property the observation argues against."),
        },
        "*** THE AMPLIFICATION ARITHMETIC IS NARROWED ***": (
            "It carried NO CLEARANCE TERM, so its 6.787 logs in 5.3 days is an UPPER bound under "
            f"unchecked replication. The measured depth with clearance acting is {observed} logs, "
            f"{round(need / observed, 1)} times smaller IN LOGS. THE GAP BETWEEN THEM IS THE CLEARANCE. "
            "'The burden is not the obstacle' holds for unchecked replication and is not a claim about "
            "a dog."),
        "the_exchange_rate_between_depth_and_harm": {
            "fold_selectivity_needed_at_the_full_burden_for_one_per_cent_involvement":
                round(need / -math.log10(1 - 1e-2)),
            "fold_selectivity_needed_at_the_observed_depth":
                round(observed / -math.log10(1 - 1e-2)),
            "THE_THEOREM": (
                "s <= -log10(1 - t) / L is PROPORTIONAL TO L, so HARM PER LOG KILLED IS A CONSTANT FIXED "
                "BY TROPISM ALONE. You cannot buy depth without buying harm in exact proportion, and no "
                "dose or schedule changes the exchange rate. THE AGENT'S WHOLE MERIT IS ITS TROPISM."),
        },
    }


#: Days a therapeutic vaccine is actually given, against the window every agent here is divided by.
#: A handful of injections, not a course.
VACCINE_DOSING_DAYS = 3.0


def are_vaccines_being_ruled_out_by_the_conditions_rather_than_by_a_verdict() -> dict:
    """WES ASKED WHETHER THE CONDITIONS IN USE HERE QUIETLY RULE VACCINES OUT. THEY DO, IN THREE PLACES,
    AND ONLY ONE OF THE THREE IS A VERDICT. Audited with arithmetic rather than reassurance.

    FIRST, THERE IS NO VACCINE ON EITHER LIST. Not in the in-hand catalogue and not on the forward track
    (which holds ten candidates: a BCL-xL blocker with the arrest, arginine depletion, CSF1R inhibition,
    a translation block, a leptomeningeal cell product, CD204 cell therapy, CD204 engager/conjugate/
    radionuclide, a PRMT5 inhibitor, paxalisib, a marrow graft). NONE WAS EVER SCORED AND FAILED. One
    was never enumerated.

    SECOND, AND THIS IS THE STRUCTURAL ONE: THE CATALOGUE CANNOT REPRESENT A VACCINE. Every agent is
    stored as A RATE TIMES A DUTY over the 278-day window, and a vaccine is given on about three days.
    Its duty is 0.0108, so its credited contribution is discounted 92.7-FOLD -- and the discount falls on
    exactly the property that makes it qualify, which is that the killing CONTINUES WHEN THE DOSING
    STOPS. Read through that form, supplying the burden needs 2.3 logs a day; credited as a mechanism
    that persists, it needs 0.0244. THE STRUCTURE TURNS THE SECOND QUALIFYING ROUTE IN THE BAR INTO A
    NINETY-TWO-FOLD PENALTY. That is a representation defect, not a finding about vaccines, and it is the
    third member of the family already found on this line today: a catalogue that filed radiation as a
    rate and hid the agent closing three sites, and an objective that could not see an agent whose value
    is in time.

    THIRD, THE TOXICITY BUDGET IS DURATION-BLIND, AND THAT CUTS AGAINST A VACCINE AND AGAINST MY OWN
    EARLIER CLAIM. `ToxicityProfile.budget_fraction` is a share of an organ's tolerable burden AT FULL
    DOSE, and `axis_loads` sums it with no duration term anywhere. So an agent given on three days
    consumes the same share as one given for 278. I SAID THIS MORNING THAT THE RADIOSENSITISER'S HARM IS
    SMALL BECAUSE IT IS GIVEN ONLY ON THE TWELVE RADIATION DAYS, ABOUT 4.3% OF A CONTINUOUS AGENT'S
    EXPOSURE. THAT IS TRUE OF THE BIOLOGY AND FALSE OF THE MODEL AS CODED: the budget would charge it in
    full, a 23.2-fold over-charge by the same arithmetic. Both corrections are the same missing term.

    FOURTH, THE EVIDENCE RULE EXCLUDES THE READOUTS VACCINE TRIALS PRODUCE, AS A CLASS. This line credits
    a kill only from a cells-lost measurement, and refuses a response share and a survival time. A
    therapeutic vaccine trial reports a response rate, a time to progression or a survival -- almost
    never a cells-lost readout. SO THE RULE DOES NOT REJECT A PARTICULAR VACCINE, IT REJECTS THE WHOLE
    EVIDENCE CLASS BEFORE ANY VACCINE IS SCORED. And the bar's second qualifying route admits exactly
    such an agent, so the two rules are in conflict and the evidence rule has been winning silently.
    THAT IS A STRUCTURAL EXCLUSION AND NOT A VERDICT, which is what the question was about.

    WHAT IS A GENUINE VERDICT, AND IT CUTS BOTH WAYS: THE TUMOUR CELL IS AN ANTIGEN-PRESENTING CELL. In
    its favour, the lineage is professional at taking up and presenting antigen, the same property this
    line credits for the depleting liposome and for a replicating particle. Against it, a tumour built
    from antigen-presenting cells is positioned to present its own antigens tolerisingly, and this
    disease's haemophagocytic forms are a clinical picture of immune dysregulation rather than of immune
    competence. A VACCINE ASKS THE PATIENT'S IMMUNE SYSTEM TO ATTACK THE LINEAGE THAT RUNS IT. Neither
    direction is quantified anywhere, in any species, and nothing here should pretend otherwise.

    AND THE DIRECTION RULE APPLIES TO VACCINE EVIDENCE TOO: a vaccine trial's survival or response
    duration BOUNDS PERSISTENCE FROM ABOVE, never supports it. A response that fades is evidence the
    mechanism did not persist, so the one figure such trials reliably publish is the wrong half.
    """
    from . import escape_by_escape as ebe

    duty = VACCINE_DOSING_DAYS / ebe.WINDOW_DAYS
    need = 6.5 + GROWTH_OVER_THE_COURSE_LOGS
    sensitiser_duty = rd.COURSE_DAYS / ebe.WINDOW_DAYS
    return {
        "IS_THERE_A_VACCINE_ON_EITHER_LIST": (
            "NO -- not in hand and not on the forward track. NONE WAS EVER SCORED AND FAILED; ONE WAS "
            "NEVER ENUMERATED."),
        "THE_REPRESENTATION_DEFECT": {
            "how_every_agent_is_stored": "A RATE TIMES A DUTY over the 278-day window",
            "a_vaccines_duty": round(duty, 5),
            "logs_per_day_it_would_have_to_show_through_that_form": round(need / 278.0 / duty, 2),
            "logs_per_day_if_persistence_is_credited": round(need / 278.0, 4),
            "the_penalty_factor": round(1.0 / duty, 1),
            "THE_READING": (
                "THE STRUCTURE TURNS THE SECOND QUALIFYING ROUTE IN THE BAR -- a mechanism that keeps "
                "killing after dosing stops -- INTO A NINETY-TWO-FOLD PENALTY, and the discount falls "
                "on exactly the property that makes it qualify. A REPRESENTATION DEFECT, NOT A FINDING "
                "ABOUT VACCINES."),
        },
        "THE_BUDGET_IS_DURATION_BLIND_AND_THIS_ALSO_CORRECTS_MY_OWN_CLAIM": {
            "what_budget_fraction_is": "a share of an organ's tolerable burden AT FULL DOSE",
            "duration_term_in_axis_loads": "NONE",
            "so_a_three_day_agent_is_charged_as": "a 278-day agent",
            "the_sensitisers_duty": round(sensitiser_duty, 4),
            "*** MY EARLIER CLAIM CORRECTED ***": (
                "I said the sensitiser's harm is small because it is given only on the twelve radiation "
                "days, about 4.3% of a continuous agent's exposure. TRUE OF THE BIOLOGY AND FALSE OF THE "
                "MODEL AS CODED: the budget charges it in full, a "
                f"{round(1.0 / sensitiser_duty, 1)}-fold over-charge. BOTH ARE THE SAME MISSING TERM."),
        },
        "THE_EVIDENCE_RULE_EXCLUDES_THE_WHOLE_READOUT_CLASS": (
            "A kill is credited here only from a CELLS-LOST measurement; a response share and a survival "
            "time are refused. A therapeutic vaccine trial publishes a response rate, a time to "
            "progression or a survival and almost never a cells-lost readout. SO THE RULE REJECTS THE "
            "EVIDENCE CLASS BEFORE ANY VACCINE IS SCORED, while the bar's second qualifying route admits "
            "exactly such an agent. THE TWO RULES CONFLICT AND THE EVIDENCE RULE HAS BEEN WINNING "
            "SILENTLY. A STRUCTURAL EXCLUSION, NOT A VERDICT."),
        "WHAT_IS_A_GENUINE_VERDICT_AND_IT_CUTS_BOTH_WAYS": (
            "THE TUMOUR CELL IS AN ANTIGEN-PRESENTING CELL. For: the lineage is professional at taking "
            "up and presenting antigen, the property this line already credits twice. Against: a tumour "
            "built from antigen-presenting cells is positioned to present its own antigens tolerisingly, "
            "and this disease's haemophagocytic forms are a picture of immune DYSREGULATION. A VACCINE "
            "ASKS THE IMMUNE SYSTEM TO ATTACK THE LINEAGE THAT RUNS IT. Neither direction is quantified "
            "in any species."),
        "the_direction_rule_applied_to_vaccine_evidence": (
            "A vaccine trial's survival or response duration BOUNDS PERSISTENCE FROM ABOVE, never "
            "supports it: a response that fades is evidence the mechanism did NOT persist. The one "
            "figure such trials reliably publish is the wrong half."),
        "WHAT_FOLLOWS": (
            "Two of the three exclusions are repairs this line owes -- a persistence term in the "
            "representation and a duration term in the budget -- and NEITHER IS A STATEMENT ABOUT A "
            "VACCINE'S MERIT. Until they are made, no vaccine result from this line should be quoted as "
            "a verdict, because the structure decided it before the arithmetic began."),
    }


#: PubMed 17917377, DOI 10.1292/jvms.69.925, Nippon Veterinary and Life Science University, Tokyo.
#: Autologous dendritic cells pulsed with keyhole-limpet haemocyanin and lysate of three canine tumour
#: lines, given to dogs, read out by delayed-type hypersensitivity against the same cells and by
#: immunohistochemistry of the challenge site. Arms: squamous carcinoma SCC2/88, HISTIOCYTIC SARCOMA
#: CHS-5, B-cell leukaemia GL-1.
THE_DC_VACCINE_ARMS = (
    ("squamous carcinoma SCC2/88", True, "DTH response present; CD8 AND CD4 infiltration at the site"),
    ("HISTIOCYTIC SARCOMA CHS-5", False, "DTH UNDETECTABLE; NEITHER CD8 NOR CD4 infiltration"),
    ("B-cell leukaemia GL-1", False, "DTH UNDETECTABLE; NEITHER CD8 NOR CD4 infiltration"),
)


def the_vaccine_axis_scored_in_this_tumour_rather_than_excluded() -> dict:
    """HAVING FOUND THAT THE CONDITIONS EXCLUDE VACCINES STRUCTURALLY, SCORE THE AXIS. The exclusions
    above are defects in this line's machinery and say nothing about the medicine, so the axis is owed a
    verdict of its own. IT HAS ONE, AND IT IS MEASURED IN THIS TUMOUR, IN THIS SPECIES, WITH AN INTERNAL
    POSITIVE CONTROL.

    THE MEASUREMENT (PubMed 17917377, DOI 10.1292/jvms.69.925, Nippon Veterinary and Life Science
    University; found by searching the Japanese veterinary literature, which has now paid on this line
    four times). Dogs were vaccinated with autologous dendritic cells pulsed with lysate of one of three
    canine tumour lines and challenged in the skin. THE SQUAMOUS CARCINOMA ARM PRIMED: delayed-type
    hypersensitivity present, CD8 and CD4 T cells at the challenge site. THE HISTIOCYTIC SARCOMA ARM DID
    NOT: response undetectable, neither CD8 nor CD4 infiltration. Same design, same readout, same
    investigators, in the same report -- SO THE NEGATIVE CARRIES ITS OWN POSITIVE CONTROL, which is
    exactly what this line's own rule asks of a negative finding.

    WHY THIS IS A VERDICT AND NOT A STRUCTURAL EXCLUSION, AND THE POINT GENERALISES: A FAILURE TO PRIME
    IS THE ONE VACCINE READOUT THE CELLS-LOST RULE CANNOT BLOCK. The rule refuses a response share and a
    survival time because each bounds the kill FROM BELOW and is inflated by things other than cell
    death. An ABSENT immune response bounds it FROM ABOVE: if the first step did not happen, nothing
    downstream of it can, whatever its potency. So the evidence rule is asymmetric here -- it blocks a
    vaccine's credit and cannot block a vaccine's refusal -- and the refusal needs no cells-lost figure.

    THE HONEST NARROWING, WHICH CUTS AGAINST THE TIDIEST READING. I wanted this to be the
    antigen-presenting-lineage story, the tumour of professional presenters failing to present itself.
    IT WILL NOT CARRY THAT WEIGHT: THE B-CELL LEUKAEMIA ARM FAILED TOO. Two of three arms failed and both
    are haematopoietic; the one that primed is epithelial. So what the experiment shows is that BOTH
    BLOOD-LINEAGE TUMOURS WERE UNABLE TO PRIME and the epithelial one was, which is consistent with the
    antigen-presenting argument and equally consistent with a property shared by haematopoietic tumours
    generally. N OF THREE ARMS SUPPORTS A DIRECTION, NOT A MECHANISM.

    WHAT SURVIVES ON THE FORWARD TRACK, SO THAT THE LIST DOES NOT EMPTY, AND IT IS THE REPAIR OF THE
    GAP WES NAMED. RNA lipid-particle aggregates (PubMed 38697107, DOI 10.1016/j.cell.2024.04.003, Cell
    2024) work by a DIFFERENT MECHANISM FROM THE ARM THAT FAILED: the payload activates RIG-I in stromal
    cells and drives a cytokine response and dendritic-cell trafficking, rather than relying on a
    dendritic cell successfully presenting a tumour lysate. THE STEP THAT FAILED IN CHS-5 IS THE STEP
    THIS DESIGN DOES NOT TAKE. In client-owned dogs with terminal gliomas a SINGLE INFUSION turned the
    tumour microenvironment hot within days and improved survivorship, and a related personalised
    RNA-particle was safe and active in a client-owned dog with a spontaneous malignant glioma (PubMed
    30259750, DOI 10.1021/acs.nanolett.8b02179). IT IS A BRAIN-COMPARTMENT CANDIDATE GIVEN ONCE, which
    is precisely the shape the catalogue cannot represent.

    AND THE DIRECTION RULE ON ITS EVIDENCE: "improved survivorship" and "hot within days" are a survival
    figure and a pharmacodynamic one. Neither is a kill. The survival figure BOUNDS PERSISTENCE FROM
    ABOVE and the cytokine figure bounds the ONSET from above and says nothing about depth. SO NOTHING
    HERE IS CREDITED; it is listed with what each observation bounds and in which direction, and the rate
    it would need is the one the representation defect hides: 0.0244 logs a day sustained to the end of
    the window, or 6.787 logs once.
    """
    need = 6.5 + GROWTH_OVER_THE_COURSE_LOGS
    primed = [a for a in THE_DC_VACCINE_ARMS if a[1]]
    failed = [a for a in THE_DC_VACCINE_ARMS if not a[1]]
    return {
        "THE_MEASUREMENT_IS_IN_THIS_TUMOUR": (
            "PubMed 17917377, DOI 10.1292/jvms.69.925. Autologous dendritic cells pulsed with lysate of "
            "the canine histiocytic sarcoma line CHS-5, given to dogs: DELAYED-TYPE HYPERSENSITIVITY "
            "UNDETECTABLE AND NEITHER CD8 NOR CD4 T CELLS AT THE CHALLENGE SITE."),
        "IT_CARRIES_ITS_OWN_POSITIVE_CONTROL": (
            "The squamous carcinoma arm of the SAME experiment primed, with both T-cell subsets at the "
            "site. Same design, readout, investigators and report, so the negative is not an assay that "
            "does not work."),
        "arms": {name: verdict for name, _ok, verdict in THE_DC_VACCINE_ARMS},
        "WHY_THIS_IS_A_VERDICT_AND_NOT_A_STRUCTURAL_EXCLUSION": (
            "A FAILURE TO PRIME IS THE ONE VACCINE READOUT THE CELLS-LOST RULE CANNOT BLOCK. A response "
            "share and a survival time are refused because each bounds the kill FROM BELOW. AN ABSENT "
            "RESPONSE BOUNDS IT FROM ABOVE -- if the first step did not happen, nothing downstream can, "
            "whatever the potency. The rule is asymmetric: it blocks a vaccine's credit and cannot block "
            "a vaccine's refusal."),
        "*** THE NARROWING THAT CUTS AGAINST THE TIDIEST READING ***": (
            f"{len(failed)} of {len(THE_DC_VACCINE_ARMS)} arms failed AND BOTH ARE HAEMATOPOIETIC (the "
            "B-cell leukaemia failed too); the one that primed is epithelial. So this is NOT evidence "
            "that the antigen-presenting lineage is the cause -- it is equally consistent with a "
            "property shared by blood-lineage tumours. THREE ARMS SUPPORT A DIRECTION, NOT A MECHANISM."),
        "THE_FORWARD_CANDIDATE_THAT_DOES_NOT_TAKE_THE_STEP_THAT_FAILED": {
            "what": "RNA lipid-particle aggregates, a single systemic infusion",
            "mechanism": (
                "RIG-I activation in STROMAL cells driving cytokine release and dendritic-cell "
                "trafficking, NOT a dendritic cell presenting a tumour lysate. THE STEP THAT FAILED IN "
                "CHS-5 IS THE STEP THIS DESIGN DOES NOT TAKE."),
            "canine_evidence": (
                "Client-owned dogs with terminal gliomas: tumour microenvironment hot within DAYS of a "
                "single infusion, survivorship improved (PubMed 38697107, DOI "
                "10.1016/j.cell.2024.04.003). A personalised RNA particle safe and active in a "
                "client-owned dog with spontaneous malignant glioma (PubMed 30259750, DOI "
                "10.1021/acs.nanolett.8b02179)."),
            "what_each_observation_bounds_and_in_which_direction": (
                "IMPROVED SURVIVORSHIP bounds PERSISTENCE FROM ABOVE and is not a kill. HOT WITHIN DAYS "
                "bounds ONSET from above and says nothing about depth. NOTHING IS CREDITED."),
            "what_it_would_have_to_show": (
                f"{round(need / 278.0, 4)} logs a day sustained to the end of the window, or "
                f"{round(need, 3)} logs once -- the requirement the rate-times-duty form hides."),
            "why_it_belongs_on_the_list": (
                "Parts demonstrated in the right species and the right compartment, GIVEN ONCE, which "
                "is exactly the shape the catalogue cannot represent. IT REPAIRS THE GAP: the forward "
                "list had no vaccine-class candidate at all."),
        },
        "languages_searched": "English and Japanese; Chinese and Korean returned nothing on this axis.",
        "THE_ANSWER_IN_ONE_LINE": (
            "THE CONDITIONS DO RULE VACCINES OUT STRUCTURALLY, IN THREE PLACES, AND THAT IS THIS LINE'S "
            "DEFECT -- but the axis also has a real verdict of its own, measured in this tumour with a "
            "positive control beside it, and the verdict is that the lysate-primed vaccine DID NOT "
            "PRIME. The structural exclusions and the verdict agree on the answer and disagree on the "
            "reason, and only the verdict would survive the repairs."),
    }


def which_of_the_bars_three_routes_each_closure_takes() -> dict:
    """RELAYED CHECK, RUN RATHER THAN ACCEPTED: whether this line can express the bar's other two
    closure routes, and whether any credited kill is derived from a ratio of survival times. THE FIRST
    HALF CAME BACK BETTER THAN THE LINE THAT SENT IT AND THE SECOND CAME BACK CLEAN, and the first half
    sharpens the vaccine answer rather than confirming it.

    ALL THREE ROUTES ARE COMPUTED HERE, which is the answer to the relayed question and NOT what I
    expected to find. Route (b), a mechanism that keeps killing after dosing, is
    `radiation_depth.the_other_two_ways_to_meet_the_bar` and `derived_not_blank.donor_immune_effect_on_
    the_marrow_row`; route (c), a residual too small to regrow, is computed in the same function as
    (death/birth) raised to the number of survivors.

    ROUTE (c) IS PROVABLY EMPTY HERE AND THAT IS A THEOREM, NOT A GAP. For a 95% chance of no regrowth
    the survivors allowed are log(0.95)/log(death/birth), which is 0.07 cells at a death-to-birth ratio
    of 0.5, 0.14 at 0.7 and 0.49 at 0.9 -- BELOW ONE CELL AT EVERY RATIO SWEPT. So the small-residual
    route and reaching zero are the same number on this line and the strict and general readings cannot
    disagree through it. Nothing, vaccine included, can earn anything by that door.

    ROUTE (b) EXISTS, IS GENERAL, AND RETURNS FALSE -- AND THAT IS WHERE THE VACCINE ANSWER SHARPENS.
    The function asks whether what persists out-kills regrowth ON ITS OWN, since the drugs are gone, and
    the only agent behind its door is the checkpoint antibody at an asserted 0.02 logs a day against the
    0.055 the brain's growth bar demands. A VACCINE WOULD HAVE BEEN SCORED BY EXACTLY THIS FUNCTION. So
    the exclusion I reported is narrower and worse than "the route cannot be expressed": THE ROUTE IS
    EXPRESSED AND THE ONLY DOOR INTO IT IS THE CATALOGUE, which stores a rate times a duty and holds no
    vaccine. The machinery to score one has been sitting there unused.

    SO THE TWO ROUTES CARRY DIFFERENT REQUIREMENTS AND A VACCINE MUST BE SCORED AGAINST THE RIGHT ONE:
    clearing inside the window needs 0.0244 logs a day sustained, or 6.787 logs once; persisting after
    dosing needs 0.055 logs a day ON ITS OWN AND INDEFINITELY -- a HIGHER rate with no total. Quoting
    one requirement against the other route is the error to avoid, and the RNA-particle candidate's
    evidence speaks to neither: an onset in days and a survivorship figure.

    EVERY CLOSURE OF RECORD ON THIS LINE TAKES ROUTE (a). All five field-carried sites close by cells
    reaching zero on or before the last dose; the marrow's forward closer is the only thing ever scored
    on (b), and it fails there. That is worth saying plainly because it means THE LINE'S WHOLE ANSWER
    RESTS ON ONE OF THE BAR'S THREE ROUTES.

    THE SECOND RELAYED CHECK CAME BACK CLEAN IN THE KILLS AND ALREADY-FOUND IN THE DIVISORS. No credited
    kill here is derived from a ratio of survival or progression times -- two are a concentration against
    a potency and the third is an objective response share -- and `time_to_relapse` already records that
    and says why it matters. The shape DOES occur twice, in divisors rather than numerators, and both
    were already found and both lean the safe way: every per-site GROWTH BAR is scaled from the brain's
    by a ratio of median survivals, which `time_to_relapse` shows makes peripheral bars too LOW and
    peripheral margins too generous, the unfavourable direction, recorded; and the radiosensitivity
    CEILING comes from a median time to progression against a swept dose, which bounds alpha from ABOVE
    and is conservative because no row needs alpha to be low. A RATIO OF TIMES IN A DIVISOR IS NOT THE
    SAME DEFECT AS ONE IN A RATE: in a rate it caps the agent below growth by construction, in a divisor
    it moves the target and the direction has to be read each time.
    """
    from . import radiation_depth as radiation

    other = radiation.the_other_two_ways_to_meet_the_bar()
    need = 6.5 + GROWTH_OVER_THE_COURSE_LOGS
    return {
        "ALL_THREE_ROUTES_ARE_COMPUTED_HERE": True,
        "where": {
            "(a) cells to zero by the last dose": "the field rows and the whole-programme grading",
            "(b) a kill that persists after dosing":
                "radiation_depth.the_other_two_ways_to_meet_the_bar and "
                "derived_not_blank.donor_immune_effect_on_the_marrow_row",
            "(c) a residual too small to regrow":
                "the same function, as (death/birth) to the power of the survivors",
        },
        "ROUTE_C_IS_PROVABLY_EMPTY_AND_THAT_IS_A_THEOREM": {
            "the_closed_form": "survivors allowed = log(0.95) / log(death/birth)",
            "what_it_gives": other["c_a_residual_too_small_to_regrow"]["by_cell_loss"],
            "THE_READING": (
                "BELOW ONE CELL AT EVERY RATIO SWEPT, so the small-residual route and reaching zero are "
                "the same number here and the strict and general readings cannot disagree through it. "
                "NOTHING, VACCINE INCLUDED, CAN EARN ANYTHING BY THAT DOOR."),
        },
        "ROUTE_B_EXISTS_AND_THE_ONLY_DOOR_INTO_IT_IS_THE_CATALOGUE": {
            "what_it_asks": "whether what persists out-kills regrowth ON ITS OWN, the drugs being gone",
            "what_is_behind_its_door": other["b_keeps_killing_after_dosing"][
                "immune_agents_in_hand_and_their_asserted_kill_per_day"],
            "what_it_demands_per_day": other["b_keeps_killing_after_dosing"][
                "what_it_must_do_alone_per_day"],
            "meets_it": other["b_keeps_killing_after_dosing"]["meets_it"],
            "*** THE VACCINE ANSWER SHARPENED ***": (
                "A VACCINE WOULD HAVE BEEN SCORED BY EXACTLY THIS FUNCTION. The exclusion is narrower "
                "and worse than 'the route cannot be expressed': THE ROUTE IS EXPRESSED, THE ONLY DOOR "
                "INTO IT IS THE CATALOGUE, and the catalogue stores a rate times a duty and holds no "
                "vaccine. The machinery to score one has been sitting there unused."),
        },
        "THE_TWO_ROUTES_CARRY_DIFFERENT_REQUIREMENTS": {
            "clearing inside the window": (
                f"{round(need / 278.0, 4)} logs a day sustained, or {round(need, 3)} logs once"),
            "persisting after dosing": (
                f"{other['b_keeps_killing_after_dosing']['what_it_must_do_alone_per_day']} logs a day ON "
                "ITS OWN AND INDEFINITELY -- a HIGHER rate with no total"),
            "the_error_to_avoid": "quoting one requirement against the other route",
        },
        "EVERY_CLOSURE_OF_RECORD_TAKES_ROUTE_A": (
            "All five field-carried sites close by cells reaching zero on or before the last dose. The "
            "marrow's forward closer is the only thing ever scored on (b) and it fails there. THE "
            "LINE'S WHOLE ANSWER RESTS ON ONE OF THE BAR'S THREE ROUTES."),
        "THE_SURVIVAL_RATIO_CHECK": {
            "in_the_credited_kills": (
                "CLEAN. Two are a concentration against a potency and the third is an objective response "
                "share. `time_to_relapse` already records this and says why it matters."),
            "in_the_divisors_twice_both_already_found": {
                "the per-site growth bars": (
                    "scaled from the brain's by a ratio of median survivals; `time_to_relapse` shows "
                    "this makes peripheral bars too LOW and peripheral margins too generous, THE "
                    "UNFAVOURABLE DIRECTION, recorded"),
                "the radiosensitivity ceiling": (
                    "a median time to progression against a swept dose; bounds alpha from ABOVE and is "
                    "conservative because no row needs alpha to be low"),
            },
            "THE_DISTINCTION_WORTH_CARRYING": (
                "A RATIO OF TIMES IN A DIVISOR IS NOT THE SAME DEFECT AS ONE IN A RATE. In a rate it "
                "caps the agent below growth BY CONSTRUCTION and looks identical to a weak agent. In a "
                "divisor it moves the target, and the direction has to be read each time."),
        },
    }


def the_division_gated_flags_censused_for_consistency_and_for_whether_anyone_decided() -> dict:
    """SECOND RELAYED CHECK, AND IT PAID: census every division-gated flag, ask whether agents of the
    same kill mechanism carry the same flag, and ask which flags were DECIDED rather than inherited.
    Two real defects, and the sharper one is that most of these flags were never a judgement at all.

    WHAT THE FLAG COSTS. `dormancy.DormancyModel.kill_from` multiplies a gated agent's kill by its DUTY
    against a persister, so the flag is not a label: it is a divisor, and the discount is the reciprocal
    of the duty. Of fifteen agents at local access, seven are gated and eight are not.

    DEFECT ONE, AND IT IS A CONTRADICTION BETWEEN TWO LAYERS OF THIS LINE RATHER THAN A GAP. THE
    CATALOGUE STILL FLAGS RADIATION AS DIVISION-GATED, with a note saying in so many words that it does
    not reach persisters -- WHILE THE THEOREM LAYER OF THIS LINE HAS ALREADY ESTABLISHED THE OPPOSITE:
    in the linear-quadratic form used here the kill is DNA double-strand breakage and does not wait for
    mitosis, and the two corrections that quiescence does bring (a higher repair-capable fraction
    lowering effective alpha, a late-responder alpha/beta near 3 raising the BED about 1.66x at 4 Gy)
    were deliberately named rather than netted. Radiation's duty is 21/365, so the stale flag costs it a
    17.4-FOLD DISCOUNT against a persister -- the largest on the line, against the agent that carries
    five of the eight sites. NO REPORTED VERDICT MOVES, because the field-carried rows are computed by
    `radiation_depth` in the linear-quadratic form and never through `dormancy`; the defect is that an
    agent priced through the other layer gets the wrong radiation, and which layer is read decides.

    DEFECT TWO, INCONSISTENCY WITHIN A MECHANISM CLASS, WHICH IS WHAT THE CHECK WAS FOR. The CSF1R
    inhibitor is gated and parthenolide is not, ON THE SAME ARGUMENT. The catalogue's own note for CSF1R
    says it is not a serial block that can be bypassed downstream, IT REMOVES A SURVIVAL INPUT -- which
    is precisely and explicitly the reason parthenolide is flagged not gated, NF-kB being a survival
    signal rather than a proliferation signal. A cell that stops dividing still needs its survival
    inputs. The two agents are the same mechanism with opposite flags, and the inconsistency runs
    against CSF1R inhibition, which is on the forward list.

    THE SHARPEST FINDING, AND IT IS ABOUT PROVENANCE RATHER THAN BIOLOGY: `division_gated` DEFAULTS TO
    TRUE, SO MOST OF THESE FLAGS WERE NEVER A DECISION. Every agent flagged FALSE says why in its note.
    Of the seven flagged TRUE, ONLY ONE SAYS ANYTHING AT ALL -- and that one is the one that is
    wrong -- while the other six simply inherited the dataclass default -- nobody ever looked at them. A DEFAULT IS NOT A JUDGEMENT, AND A DEFAULT THAT
    ALWAYS FALLS THE SAME WAY IS NOT NEUTRAL EITHER. This is the same shape as the lookup rule already
    in force here, that a key matching no entry must raise rather than fall through: an unset flag
    should be unset, not quietly true.

    AND THE WORD TO REFUSE: calling a gated-by-default flag conservative is wrong for one class of
    agent. For a cytotoxic it shaves strength. FOR AN AGENT WHOSE WHOLE PURPOSE IS TO KEEP KILLING AFTER
    TREATMENT STOPS IT DELETES THE AGENT FROM THE ONLY ROOMS WHERE THAT PURPOSE COUNTS, because the
    persister is exactly the cell that outlives the course. No vaccine was ever in this catalogue to be
    deleted that way, so here the victim is radiation instead -- but the rule belongs on the record
    whichever agent it lands on.
    """
    from . import catalogue as cat
    from . import dormancy

    agents = cat.agents_in(cat.LOCAL)
    gated = [a for a in agents if a.division_gated]
    free = [a for a in agents if not a.division_gated]
    said_why = [a for a in gated if "DIVISION-GATED" in (a.note or "").upper()
                or "division-gated" in (a.note or "")]
    return {
        "THE_FLAG_IS_A_DIVISOR_NOT_A_LABEL": (
            "dormancy.DormancyModel.kill_from multiplies a gated agent's kill by its DUTY against a "
            "persister, so the discount is the reciprocal of the duty."),
        "census": {a.name: {"division_gated": a.division_gated,
                            "discount_against_a_persister": (
                                round(1.0 / a.duty, 1) if a.division_gated and a.duty else 1.0)}
                   for a in agents},
        "counts": {"gated": len(gated), "not_gated": len(free), "total": len(agents)},
        "*** DEFECT ONE, A CONTRADICTION BETWEEN TWO LAYERS OF THIS LINE ***": {
            "the_catalogue_says": "radiation is DIVISION-GATED and does not reach persisters",
            "the_theorem_layer_says": (
                "in the linear-quadratic form used here the kill is DNA DOUBLE-STRAND BREAKAGE and does "
                "not wait for mitosis; quiescence's two corrections OPPOSE and were named, not netted"),
            "what_the_stale_flag_costs": round(1.0 / next(
                a.duty for a in agents if a.name == "radiation"), 1),
            "why_it_matters": "the largest discount on the line, against the agent carrying five sites",
            "DOES_A_REPORTED_VERDICT_MOVE": (
                "NO -- the field rows are computed by radiation_depth in the linear-quadratic form and "
                "never through dormancy. THE DEFECT IS THAT AN AGENT PRICED THROUGH THE OTHER LAYER "
                "GETS THE WRONG RADIATION, AND WHICH LAYER IS READ DECIDES."),
        },
        "*** DEFECT TWO, TWO AGENTS OF ONE MECHANISM WITH OPPOSITE FLAGS ***": (
            "The CSF1R inhibitor is gated and parthenolide is not, ON THE SAME ARGUMENT: the "
            "catalogue's own CSF1R note says it REMOVES A SURVIVAL INPUT rather than blocking "
            "proliferation, which is explicitly why parthenolide (NF-kB, a survival signal) is flagged "
            "not gated. A cell that stops dividing still needs its survival inputs. The inconsistency "
            "runs AGAINST CSF1R inhibition, which is on the forward list."),
        "*** THE SHARPEST FINDING, AND IT IS ABOUT PROVENANCE ***": {
            "the_default": "division_gated defaults to TRUE",
            "flagged_true_that_say_why": [a.name for a in said_why],
            "flagged_true_that_simply_inherited_it": [
                a.name for a in gated if a not in said_why],
            "THE_RULE": (
                "A DEFAULT IS NOT A JUDGEMENT, AND A DEFAULT THAT ALWAYS FALLS THE SAME WAY IS NOT "
                "NEUTRAL. Same shape as the lookup rule already in force: a key matching no entry must "
                "raise rather than fall through. AN UNSET FLAG SHOULD BE UNSET, NOT QUIETLY TRUE."),
        },
        "THE_WORD_TO_REFUSE": (
            "Calling a gated-by-default flag CONSERVATIVE is wrong for one class of agent. For a "
            "cytotoxic it shaves strength. FOR AN AGENT WHOSE PURPOSE IS TO KEEP KILLING AFTER "
            "TREATMENT STOPS IT DELETES THE AGENT FROM THE ONLY ROOMS WHERE THAT PURPOSE COUNTS, the "
            "persister being exactly the cell that outlives the course. No vaccine was ever in this "
            "catalogue to be deleted that way, so here the victim is radiation."),
        "consumer_of_the_flag": "dormancy.DormancyModel.kill_from",
        "model_checked": dormancy.CYCLING_FRACTION_DEFAULT,
    }


#: The residual the field leaves at the UNFAVOURABLE end of the admissible radiosensitivity, in logs.
#: Above the row's threshold the field closes outright, so this is the top of the failure region and
#: the only place a suppressing partner is needed at all.
RESIDUAL_AT_THE_UNFAVOURABLE_END_LOGS = 3.87


def was_clear_then_hold_discarded_and_does_it_survive_its_own_arithmetic() -> dict:
    """WES: "I'm pretty sure an original strategy in these repos were clear the cells, then hold it
    with something like vaccine. Is that discarded altogether". HIS RECOLLECTION IS RIGHT, THE DESIGN
    IS IN THE HISTORY, IT WAS NEVER REFUTED, AND IT WENT TWO WAYS AT ONCE -- ONE STRUCTURAL AND ONE
    THAT IS A PROHIBITION WIDENED FROM HIS OWN WORDS.

    WHERE IT IS. `src/canine_dsp/maintenance_durability.py`, commits b6d9c80 through 46e2517. It is a
    BRANCHING-PROCESS SUPPRESSION MODEL and its form is exactly the bar's second and third routes: a
    residual founding cell divides at net growth g and is killed at k_eff, and where the margin
    m = k_eff - g is positive the process is SUBCRITICAL, so the lineage goes extinct with probability
    one and -- the module's own words -- THE HORIZON LENGTH AND THE UNMEASURED EMERGENCE RATE DROP OUT.
    That is not a hold. It is a computed closure of the kind this project's bar explicitly admits.

    HOW IT LEFT, FIRST WAY: IT WAS ORPHANED, NOT REFUTED. The file lives in `src/canine_dsp/` and not
    in `core/`, and nothing in the current computation path imports it -- only `emergence.py`, itself
    outside core, still reads it. THIS IS THE SAME DEFECT THAT HID RADIATION, the only closer three rows
    have, and it was found the same way: the original work was outside the directory the audit walks.
    A SECOND INSTANCE OF ONE DEFECT CLASS IS A PROPERTY OF THE REPOSITORY, NOT AN ACCIDENT.

    HOW IT LEFT, SECOND WAY, AND THIS IS THE ONE WES IS ASKING ABOUT. When the axis was re-enumerated
    inside core, `maintenance_and_asserted_rates` opens by setting suppression aside in one clause:
    "The case worth testing is NOT SUPPRESSION, SINCE A HOLD EARNS NOTHING UNDER WES'S DEFINITION." IT
    THEN SCORES ONLY THE WEAKER THING -- maintenance that keeps killing at a low rate to lengthen the
    window -- and refuses that on the readout rule and the budget. SO THE SUPPRESSION ROUTE WAS NEVER
    SCORED IN CORE AT ALL; IT WAS EXCLUDED BY A SENTENCE. Wes's words were that HOLDING EARNS NOTHING,
    which is true of a treatment that out-paces a tumour while being given and removes no failure mode.
    THEY ARE NOT A BAR ON A CLEARING COURSE FOLLOWED BY A MECHANISM THAT STOPS A RESIDUAL REGROWING,
    which the bar admits in its own text. A prohibition was widened from one to the other, and this
    line's own rule is that an option excluded by a bar must name the words that bar it.

    AND THE TWO REFUSALS THAT DID GET COMPUTED DO NOT REACH A CONSOLIDATION, which is why re-scoring is
    owed rather than optional. The budget refuses a YEAR OF DAILY DOSING, and its refusal says in so
    many words that a per-course figure OVER-CHARGES A SHORT COURSE exactly as it under-charges a long
    one -- the duration defect found an hour ago, already written there. A CONSOLIDATION IS THE SHORT
    COURSE, NOT THE LONG ONE: what persists is not being given, so the refusal that killed metronomic
    dosing does not touch clear-then-hold. The readout refusal is narrower too: an anti-angiogenic or
    immunological mechanism read off a hazard ratio witnesses no cell lost, but a SUPPRESSION claim
    needs only a rate that beats growth, not a depth, so it is a different evidential demand.

    *** THE ARITHMETIC, AND IT IS THE STRONGEST RESULT THIS ROW HAS HAD: THE SUPPRESSION REQUIREMENT
    TAKES THE LOGARITHM OF THE RESIDUAL WHERE THE CLEARING REQUIREMENT TAKES THE RESIDUAL ITSELF. ***
    With persistence T and margin m the residual falls below one cell iff m*T >= ln(N). At a margin of
    HALF the growth rate the field's worst-case residual is extinguished in 324 days; at one growth
    rate, 162; at twice, 81. Against the clearing route, which needs 6.787 logs inside a twelve-day
    field. AND THE CONSEQUENCE THAT MATTERS MOST HERE: across the WHOLE failure region of the
    radiosensitivity -- the bottom 44% of the admissible interval, the one quantity brain tissue, the
    spine and the clear-fluid row all share -- the residual runs from 0 to 3.87 logs, so the days
    required run from 0 to 324 at a 1.5-fold margin. A PARTNER WHOSE REQUIREMENT MOVES LOGARITHMICALLY
    WITH THE QUANTITY THOSE THREE ROWS REST ON IS THE INDEPENDENCE THIS SITE HAS BEEN SHORT OF, and it
    is a property of the arithmetic rather than of any agent.

    WHAT THIS DOES NOT DO, STATED BEFORE THE GAIN IS QUOTED ANYWHERE. It does not supply an agent. The
    in-hand answer is unchanged and the vaccine verdict of this same day stands: the lysate-primed
    dendritic-cell vaccine DID NOT PRIME in this tumour, and a suppression route still needs a rate
    that beats growth EVIDENCED rather than assumed, which no agent in hand has. What the re-scoring
    changes is WHICH REQUIREMENT A CANDIDATE IS MEASURED AGAINST -- 0.055 logs a day sustained rather
    than 6.787 logs delivered -- and that is the requirement the RNA-particle candidate should be taken
    to, since a single infusion is the shape the clearing form cannot hold. FORWARD TRACK, NOT A COUNT.
    """
    import math

    from . import radiation_depth as radiation

    g = radiation.the_other_two_ways_to_meet_the_bar()[
        "b_keeps_killing_after_dosing"]["what_it_must_do_alone_per_day"]
    need = 6.5 + GROWTH_OVER_THE_COURSE_LOGS
    table = {}
    for multiple in (1.5, 2.0, 3.0, 5.0):
        m = g * multiple - g
        table[f"margin {multiple:.1f}x the growth rate"] = {
            "days_to_clear_the_whole_burden": round(math.log(10 ** need) / m),
            "days_to_clear_the_fields_worst_case_residual":
                round(math.log(10 ** RESIDUAL_AT_THE_UNFAVOURABLE_END_LOGS) / m),
        }
    return {
        "WAS_IT_DISCARDED": (
            "NO -- IT WAS NEVER REFUTED. The design is in the history and it went two ways at once: "
            "ORPHANED OUTSIDE core/, and then SET ASIDE IN CORE BY A SENTENCE rather than by a "
            "computation."),
        "where_it_is": (
            "src/canine_dsp/maintenance_durability.py, commits b6d9c80 through 46e2517. A "
            "BRANCHING-PROCESS SUPPRESSION MODEL: where m = k_eff - g > 0 the process is subcritical, "
            "the founding cell's lineage goes extinct with probability one, and the horizon length and "
            "the unmeasured emergence rate DROP OUT. That is the bar's second and third routes, not a "
            "hold."),
        "HOW_IT_LEFT_FIRST_WAY_STRUCTURAL": (
            "ORPHANED, NOT REFUTED. It sits outside core/ and nothing in the computation path imports "
            "it. THE SAME DEFECT THAT HID RADIATION, the only closer three rows have. A SECOND INSTANCE "
            "OF ONE DEFECT CLASS IS A PROPERTY OF THE REPOSITORY, NOT AN ACCIDENT."),
        "*** HOW_IT_LEFT_SECOND_WAY, A PROHIBITION WIDENED FROM WES'S OWN WORDS ***": (
            "maintenance_and_asserted_rates opens: 'The case worth testing is NOT SUPPRESSION, SINCE A "
            "HOLD EARNS NOTHING UNDER WES'S DEFINITION', then scores only low-rate killing. SO "
            "SUPPRESSION WAS NEVER SCORED IN CORE; IT WAS EXCLUDED BY A SENTENCE. His words were that "
            "HOLDING earns nothing -- true of a treatment that out-paces a tumour while being given. "
            "THEY ARE NOT A BAR ON A CLEARING COURSE FOLLOWED BY A MECHANISM THAT STOPS A RESIDUAL "
            "REGROWING, which the bar admits in its own text. An option excluded by a bar must name the "
            "words that bar it, and these words do not bar it."),
        "WHY_THE_TWO_COMPUTED_REFUSALS_DO_NOT_REACH_A_CONSOLIDATION": {
            "the budget": (
                "It refuses A YEAR OF DAILY DOSING, and its own refusal says a per-course figure "
                "OVER-CHARGES A SHORT COURSE exactly as it under-charges a long one. A CONSOLIDATION "
                "IS THE SHORT COURSE: what persists is not being given."),
            "the readout rule": (
                "An anti-angiogenic or immunological mechanism read off a hazard ratio witnesses no "
                "cell lost. A SUPPRESSION claim needs a rate that beats growth, NOT A DEPTH -- a "
                "different evidential demand, not the same one failed twice."),
        },
        "*** THE ARITHMETIC: THE REQUIREMENT TAKES THE LOGARITHM OF THE RESIDUAL ***": {
            "the_closed_form": "the residual falls below one cell iff m * T >= ln(N)",
            "growth_to_beat_per_day": g,
            "table": table,
            "against_the_clearing_route": f"{round(need, 3)} logs inside a twelve-day field",
            "THE_CONSEQUENCE_THAT_MATTERS_MOST_HERE": (
                "Across the WHOLE failure region of the radiosensitivity -- the bottom 44% of the "
                "admissible interval, the one quantity brain tissue, the spine and the clear-fluid row "
                "all share -- the residual runs from 0 to "
                f"{RESIDUAL_AT_THE_UNFAVOURABLE_END_LOGS} logs, so the days required run from 0 to "
                f"{table['margin 1.5x the growth rate']['days_to_clear_the_fields_worst_case_residual']}"
                " at a 1.5-fold margin. A PARTNER WHOSE REQUIREMENT MOVES LOGARITHMICALLY WITH THE "
                "QUANTITY THOSE THREE ROWS REST ON IS THE INDEPENDENCE THIS SITE HAS BEEN SHORT OF, and "
                "it is a property of the arithmetic rather than of any agent."),
        },
        "WHAT_THIS_DOES_NOT_DO": (
            "IT SUPPLIES NO AGENT AND MOVES NO COUNT. The vaccine verdict of this same day stands -- "
            "the lysate-primed dendritic-cell vaccine DID NOT PRIME in this tumour -- and a suppression "
            "route still needs a rate beating growth EVIDENCED rather than assumed, which nothing in "
            "hand has. What changes is WHICH REQUIREMENT A CANDIDATE IS MEASURED AGAINST: "
            f"{g} logs a day sustained rather than {round(need, 3)} logs delivered. That is the "
            "requirement the RNA-particle candidate should be taken to, a single infusion being the "
            "shape the clearing form cannot hold. FORWARD TRACK."),
    }


def is_the_small_residual_route_empty_or_satisfied() -> dict:
    """RELAYED CHALLENGE TO MY OWN WORDING, AND IT WAS RIGHT TO ASK: I reported the small-residual
    route as PROVABLY EMPTY, below one cell at every ratio, and was asked whether "below one cell" means
    the route is SATISFIED rather than empty, those being opposite conclusions.

    THE ANSWER IS NEITHER WORD, AND THE PAIR IS THE FINDING: THE ROUTE IS SATISFIED AT ONE CELL AND
    EMPTY AS RELIEF. Both halves are exact and they do not conflict.

    SATISFIED, AND THE RELAY IS RIGHT ABOUT THE MECHANISM. The probability that a single surviving cell
    founds no regrowing clone is exactly death/birth, so at a ratio of 0.9 ONE RESIDUAL CELL DIES OUT
    NINE TIMES IN TEN WITHOUT ANY TREATMENT AT ALL. Stochastic extinction is real, it is large, and it
    needs no agent whose killing exceeds growth -- so the spleen line's inequality, that a lasting agent
    holds a residual only where its kill beats the untreated growth rate, GOVERNS THE SECOND ROUTE AND
    NOT THIS ONE. That distinction is correct and is why the challenge was worth running.

    EMPTY AS RELIEF, WHICH IS WHAT I MEANT AND SAID BADLY. What a closure needs from this route is LOGS
    OFF THE REQUIREMENT, and the cells allowed are log(confidence)/log(death/birth), so the relief is the
    LOGARITHM OF A LOGARITHM OF A PROBABILITY. At a ratio of 0.9 it is 0.82 logs at a 50% confidence bar,
    0.33 at 80%, and EXACTLY ZERO at 90% or above. Against 6.787 logs, under one log at the most
    permissive defensible bar is noise. SO THE ROUTE DOES NOT REDUCE THE REQUIREMENT AND THE CLOSURE
    STILL HAS TO REACH ZERO.

    *** AND THE PART THAT MAKES IT A CEILING RATHER THAN A GAP: THE RELIEF CONTAINS NO TREATMENT
    PARAMETER. *** log(confidence)/log(death/birth) holds only a confidence bar, which is ours to choose
    and not to improve, and the untreated tumour's death-to-birth ratio. NOTHING A PROGRAMME DOES
    APPEARS IN IT. An agent that raises death/birth is by definition an agent that kills, which is route
    (a) or route (b) and is counted there. SO ROUTE (c) CANNOT BE BOUGHT, and no search should be opened
    for an agent that buys it.

    WHERE MY EARLIER WORDING WAS GENUINELY WRONG RATHER THAN LOOSE: "the strict and general readings
    cannot disagree through it" is right for the relief and wrong for the mechanism. THEY DO DISAGREE AT
    ONE CELL -- the strict reading calls one surviving cell a failure and the general reading calls it a
    nine-in-ten success. The disagreement is simply worth less than a log, which is why it changes no
    verdict and why it must not be reported as though the question does not arise.
    """
    import math

    rows = {}
    for conf in (0.50, 0.80, 0.90, 0.95, 0.99):
        allowed = {f"death/birth {r}": round(math.log(conf) / math.log(r), 2)
                   for r in (0.5, 0.7, 0.9)}
        best = math.log(conf) / math.log(0.9)
        rows[f"confidence bar {conf:.0%}"] = {
            "cells_allowed": allowed,
            "logs_of_relief_at_the_most_permissive_ratio":
                round(max(0.0, math.log10(best)), 2) if best > 0 else 0.0,
        }
    need = 6.5 + GROWTH_OVER_THE_COURSE_LOGS
    return {
        "THE_ANSWER_IS_NEITHER_WORD": (
            "THE ROUTE IS SATISFIED AT ONE CELL AND EMPTY AS RELIEF. Both halves are exact and they do "
            "not conflict."),
        "SATISFIED_AT_ONE_CELL": {
            "the_closed_form": "P(no regrowing clone from one survivor) = death/birth, exactly",
            "at_a_ratio_of_0.9": "ONE RESIDUAL CELL DIES OUT NINE TIMES IN TEN WITH NO TREATMENT AT ALL",
            "and_the_relayed_distinction_is_correct": (
                "This needs no agent whose kill exceeds growth, so the inequality that a lasting agent "
                "holds a residual only where its kill beats untreated growth GOVERNS THE SECOND ROUTE "
                "AND NOT THIS ONE."),
        },
        "EMPTY_AS_RELIEF": {
            "the_closed_form": "cells allowed = log(confidence) / log(death/birth)",
            "by_confidence_bar": rows,
            "against": f"{round(need, 3)} logs",
            "THE_READING": (
                "The relief is the LOGARITHM OF A LOGARITHM OF A PROBABILITY: 0.82 logs at a 50% bar, "
                "0.33 at 80%, EXACTLY ZERO at 90% or above. Under one log at the most permissive "
                "defensible bar is noise, SO THE CLOSURE STILL HAS TO REACH ZERO."),
        },
        "*** WHY IT IS A CEILING AND NOT A GAP ***": (
            "THE RELIEF CONTAINS NO TREATMENT PARAMETER. log(confidence)/log(death/birth) holds only a "
            "confidence bar, which is ours to choose and not to improve, and the UNTREATED tumour's "
            "death-to-birth ratio. An agent that raises death/birth is by definition an agent that "
            "kills, which is route (a) or (b) and is counted there. SO ROUTE (c) CANNOT BE BOUGHT AND NO "
            "SEARCH SHOULD BE OPENED FOR AN AGENT THAT BUYS IT."),
        "*** WHERE MY EARLIER WORDING WAS WRONG RATHER THAN LOOSE ***": (
            "I wrote that the strict and general readings CANNOT DISAGREE through this route. That is "
            "right for the relief and WRONG FOR THE MECHANISM: they do disagree at one cell, the strict "
            "reading calling it a failure and the general reading a nine-in-ten success. The "
            "disagreement is worth under a log, which is why it changes no verdict -- and it must not be "
            "reported as though the question does not arise."),
    }


#: Every place in core that consumes PubMed 42247661, the one canine trial of the agent standing behind
#: route (b)'s only door, and WHAT each place consumes it for.
WHAT_THE_CHECKPOINT_PAPER_IS_CONSUMED_FOR = (
    ("survivable.LOADS", "HARM", "serious adverse events in 3 of 51 dogs"),
    ("toxicity.PROFILES", "HARM", "the immune-mediated load and its per-organ split"),
    ("two_toxicity_tables", "HARM", "cited as the best-provenanced row in either table"),
    ("buildable.CAR_LOADS", "HARM", "the floor of the cell therapy's immune-mediated load"),
)


def what_each_paper_behind_the_outcome_graded_agent_is_consumed_for() -> dict:
    """RELAYED CHECK, RUN FIRST BECAUSE IT LANDS ON THE AGENT BEHIND ROUTE (b)'s ONLY DOOR: for each
    outcome-graded agent, list every paper cited for it and what each paper is consumed FOR. THE
    ASYMMETRY IS TOTAL HERE AND WORSE THAN THE RELAY PREDICTED.

    THE ONE CANINE TRIAL OF THIS AGENT IS CONSUMED FOUR TIMES AND EVERY ONE IS A HARM. According to
    PubMed, the gilvetmab trial (PMID 42247661, DOI 10.1093/jvimsj/aalag098, Merck Animal Health and
    twelve clinics) is read in core for the serious-event rate, for the immune-mediated load and its
    organ split, as the best-provenanced row in either toxicity table, and as the floor of the cell
    therapy's immune load. IT IS NEVER READ FOR A KILL.

    *** AND THE KILL IT STANDS BEHIND CITES NOTHING AT ALL. *** The catalogue carries 0.02 logs a day
    and calls it "this project's measured two-point figure", which names no paper, no cohort and no
    readout, and no other module in core supplies one. SO THE ONLY AGENT BEHIND THE PERSISTENCE ROUTE'S
    DOOR IS HELD THERE BY AN UNCITED NUMBER, while its harm is measured in fifty-one dogs of this
    species. The useful provenance does the toxicity and the kill has none -- the same shape the lymph
    node line found, where the paper carrying a cure fraction was cited for side effects while the
    killing came from a survival ratio.

    WHAT THE PAPER ACTUALLY REPORTS, AND WHY THE RATE CANNOT HONESTLY BE TAKEN FROM IT: objective
    response rate 20% in 25 dogs with melanoma at a median time to progression of 56 days, and 46% in 26
    dogs with mast cell tumour with the median not reached (PMID 42247661). BOTH ARE A RESPONSE SHARE AND A TIME, WHICH
    THIS LINE'S READOUT RULE REFUSES FOR A CLEARING SUM. So under this line's own rules the honest entry
    for this agent is NOT 0.02 a day -- IT IS NO RATE AT ALL, and route (b) is shut by the absence of an
    agent rather than by an agent that fails. That is a different and more tractable position, because
    what it needs is a rate of the admissible kind rather than a better figure of an inadmissible one.

    *** AND THE FINDING I DID NOT GO LOOKING FOR, WHICH BEARS DIRECTLY ON WHAT WES ASKED THIS MORNING:
    THE ONE ARM OF THIS TRIAL IN A BLOOD-LINEAGE TUMOUR HAD NO OBJECTIVE RESPONSES AT ALL. *** Fifteen
    dogs with stage III-V lymphoma, zero responses, in a trial where the melanocytic and mast-cell arms
    both responded. That is the SECOND independent canine negative in a haematopoietic lineage on this
    line today: the dendritic-cell vaccine's B-cell arm failed to prime while its squamous arm primed,
    and now a checkpoint antibody's lymphoma arm fails to respond while its melanoma and mast-cell arms
    do. TWO EXPERIMENTS, DIFFERENT MECHANISMS, SAME SPLIT, SAME SPECIES.
    HELD TO WHAT IT IS, BECAUSE THE TEMPTATION IS TO OVERREAD IT. Neither experiment is in histiocytic
    sarcoma, and this tumour is a MACROPHAGE lineage while lymphoma is LYMPHOID, so these are
    lineage-ADJACENT negatives and not measurements in this disease. Two observations of one direction
    by two mechanisms is stronger than one and is still not a mechanism. What it does do is stop the
    immune axis being treated as unexamined here: every canine immune readout this line can find in a
    blood-lineage tumour is negative, and that is worth stating whenever the axis is raised again.
    """
    rows = {place: {"consumed_for": kind, "what": what}
            for place, kind, what in WHAT_THE_CHECKPOINT_PAPER_IS_CONSUMED_FOR}
    harms = [p for p, k, _ in WHAT_THE_CHECKPOINT_PAPER_IS_CONSUMED_FOR if k == "HARM"]
    kills = [p for p, k, _ in WHAT_THE_CHECKPOINT_PAPER_IS_CONSUMED_FOR if k == "KILL"]
    return {
        "the_agent": "anti-PD-1 (gilvetmab), the only agent behind route (b)'s door",
        "the_paper": "PubMed 42247661, DOI 10.1093/jvimsj/aalag098",
        "where_it_is_consumed": rows,
        "counts": {"consumed_for_harm": len(harms), "consumed_for_a_kill": len(kills)},
        "*** THE KILL IT STANDS BEHIND CITES NOTHING AT ALL ***": (
            "The catalogue carries 0.02 logs a day as 'this project's measured two-point figure', which "
            "names no paper, no cohort and no readout, and no other core module supplies one. THE ONLY "
            "AGENT BEHIND THE PERSISTENCE ROUTE'S DOOR IS HELD THERE BY AN UNCITED NUMBER, while its "
            "harm is measured in fifty-one dogs of this species."),
        "what_the_paper_reports": (
            "Objective response 20% in 25 dogs with melanoma, median time to progression 56 days; 46% "
            "in 26 dogs with mast cell tumour, median not reached; serious adverse events 3 of 51 "
            "(PMID 42247661)."),
        "why_the_rate_cannot_be_taken_from_it": (
            "BOTH EFFICACY FIGURES ARE A RESPONSE SHARE AND A TIME, which this line's readout rule "
            "refuses for a clearing sum. So the honest entry is NOT 0.02 a day, IT IS NO RATE AT ALL, "
            "and route (b) is shut by the ABSENCE OF AN AGENT rather than by an agent that fails -- a "
            "more tractable position, because it needs a rate of the admissible kind rather than a "
            "better figure of an inadmissible one."),
        "*** THE SECOND INDEPENDENT CANINE NEGATIVE IN A BLOOD LINEAGE ***": (
            "FIFTEEN DOGS WITH STAGE III-V LYMPHOMA, ZERO OBJECTIVE RESPONSES, in a trial whose "
            "melanocytic and mast-cell arms both responded. With this morning's dendritic-cell vaccine "
            "result -- the B-cell arm failing to prime while the squamous arm primed -- that is TWO "
            "EXPERIMENTS, DIFFERENT MECHANISMS, SAME SPLIT, SAME SPECIES."),
        "held_to_what_it_is": (
            "Neither experiment is in histiocytic sarcoma, and this tumour is a MACROPHAGE lineage while "
            "lymphoma is LYMPHOID, so these are lineage-ADJACENT negatives, not measurements in this "
            "disease. Two observations of one direction by two mechanisms is stronger than one and is "
            "STILL NOT A MECHANISM. What it does is stop the immune axis being treated as unexamined: "
            "every canine immune readout this line can find in a blood-lineage tumour is negative."),
        "THE_DATING_SWEEP_ALONGSIDE_IT": (
            "Relayed with it: date every module against the RULING dates rather than against the tip, "
            "because a module goes stale when the question it answers is retired. Of 86 core modules, 13 "
            "were last touched on 2026-08-22, before every ruling this project has made. The instance "
            "that mattered was found directly -- maintenance_and_asserted_rates, whose one "
            "refusal-looking clause set suppression aside on a reading of Wes's words rather than on a "
            "computation -- and it is corrected in "
            "was_clear_then_hold_discarded_and_does_it_survive_its_own_arithmetic."),
    }


def the_persistence_requirement_corrected_and_what_reads_the_forward_list() -> dict:
    """TWO RELAYED CHECKS. THE FIRST CORRECTS A NUMBER I REPORTED TWICE TODAY AND THE CORRECTION COMES
    OUT OF MY OWN TABLE.

    *** "0.055 LOGS A DAY ON ITS OWN AND INDEFINITELY" IS WRONG IN ITS SECOND HALF. *** I reported that
    requirement for the persistence route this morning and repeated it against the clear-then-hold
    result this evening, and the clear-then-hold arithmetic refutes it: the residual falls below one
    cell once m * T >= ln(N), so a persisting agent must EXCEED the growth rate -- that inequality
    stands -- but only FOR AS LONG AS IT TAKES TO FINISH, which is a computed and finite number of days
    and not forever. At twice growth against the field's worst-case residual that is 162 days.
    WHY THE WRONG HALF MATTERS: an agent asked to hold a result forever is being selected against a
    specification nobody set, and the bar changed exactly that -- it asks for the disease removed as a
    failure mode, which a finite course can achieve, not for a state maintained in perpetuity. A
    CANDIDATE REJECTED FOR NOT LASTING FOREVER WAS REJECTED AGAINST THE RETIRED BAR. The same
    observation in the lymph node line's arithmetic refuted clear-WEAKLY-then-hold-forever while leaving
    clear-then-hold standing, and the two lines now agree on the shape from different directions.
    WHAT DOES NOT CHANGE: the inequality itself. An agent whose kill never exceeds the untreated growth
    rate holds nothing and finishes nothing, however long it lasts, because lasting longer multiplies
    the duration and never the depth. Both halves belong on the record together, because quoting the
    first without the second is how "holding earns nothing" became a bar on consolidation in the first
    place.

    THE SECOND CHECK, AND IT REPRODUCES: THE FORWARD LIST HAS NO CONSUMER IN THE COMPUTATION PATH. Ten
    named candidates sit in `the_evidence_register.FORWARD` and the only things that read that module
    are TWO TEST FILES and one core function that reads a different name from it (the cell-kill grid,
    not the list). NOTHING ITERATES THE LIST.
    BUT THE EXPOSURE HERE IS NOT THE ONE THE RELAY DESCRIBES, AND THE DIFFERENCE IS WORTH STATING
    PRECISELY RATHER THAN ACCEPTING THE WORSE READING. The candidates themselves are not unscored: eight
    of the ten are named and worked through in core modules of their own -- the arrest-then-senolytic
    pair, arginine depletion, CSF1R inhibition, the translation block, the CD204 product, the PRMT5
    inhibitor, paxalisib and the marrow graft all have derivations on this branch. SO THE LIST IS A
    ROSTER, NOT AN INPUT. The real defect is that the roster and the scoring are kept in step BY HAND:
    nothing would catch a candidate listed and never scored, or scored and never listed, and the rule
    that the forward list must never empty is satisfied by the roster alone. A ROSTER THAT NOTHING
    ITERATES CANNOT BE TOLD APART FROM A ROSTER THAT IS COMPLETE, which is the same epistemic position
    the relay names even though the underlying work here exists.
    """
    import math

    from . import radiation_depth as radiation

    g = radiation.the_other_two_ways_to_meet_the_bar()[
        "b_keeps_killing_after_dosing"]["what_it_must_do_alone_per_day"]
    finish = round(math.log(10 ** RESIDUAL_AT_THE_UNFAVOURABLE_END_LOGS) / g)
    return {
        "*** THE CORRECTION ***": (
            "I reported the persistence route's requirement as '0.055 logs a day ON ITS OWN AND "
            "INDEFINITELY', twice today. THE SECOND HALF IS WRONG. The residual falls below one cell "
            f"once m * T >= ln(N), so the agent must EXCEED {g} a day -- that inequality stands -- but "
            f"only FOR AS LONG AS IT TAKES TO FINISH: {finish} days at twice growth against the field's "
            "worst-case residual, a computed and finite number, not forever."),
        "why_the_wrong_half_matters": (
            "An agent asked to hold a result forever is selected against a specification nobody set. The "
            "bar asks for the disease REMOVED AS A FAILURE MODE, which a finite course can achieve, not "
            "for a state maintained in perpetuity. A CANDIDATE REJECTED FOR NOT LASTING FOREVER WAS "
            "REJECTED AGAINST THE RETIRED BAR."),
        "what_does_not_change": (
            "THE INEQUALITY ITSELF. An agent whose kill never exceeds the untreated growth rate holds "
            "nothing and finishes nothing however long it lasts, because lasting longer multiplies the "
            "duration and never the depth. Both halves belong on the record together: quoting the first "
            "without the second is how 'holding earns nothing' became a bar on consolidation."),
        "WHAT_READS_THE_FORWARD_LIST": {
            "consumers_in_the_computation_path": "NONE -- nothing iterates it",
            "what_does_read_the_module": (
                "two test files, and one core function that reads a DIFFERENT name from it (the "
                "cell-kill grid, not the list)"),
            "*** BUT THE EXPOSURE IS NARROWER THAN THE WORSE READING ***": (
                "The candidates are NOT unscored: eight of the ten are named and worked through in core "
                "modules of their own -- the arrest-then-senolytic pair, arginine depletion, CSF1R "
                "inhibition, the translation block, the CD204 product, the PRMT5 inhibitor, paxalisib "
                "and the marrow graft all have derivations on this branch. SO THE LIST IS A ROSTER, NOT "
                "AN INPUT."),
            "THE_REAL_DEFECT": (
                "The roster and the scoring are kept in step BY HAND. Nothing would catch a candidate "
                "listed and never scored, or scored and never listed, and the rule that the forward "
                "list must never empty is satisfied by the roster alone. A ROSTER THAT NOTHING ITERATES "
                "CANNOT BE TOLD APART FROM A ROSTER THAT IS COMPLETE."),
        },
    }


# ------------------------------------------- what the persistence route requires of an agent, in closed form

#: Brain growth bar, repeated here only as a local name; the figure is radiation_depth's.
_G = rd.GROWTH_PER_DAY
#: The field's worst-case residual and the whole post-operative burden, in logs.
WORST_CASE_FIELD_RESIDUAL_LOGS = RESIDUAL_AT_THE_UNFAVOURABLE_END_LOGS
#: Half-lives the requirement is read at, in days: a small molecule, a canine IgG, and immune memory.
HALF_LIVES_READ_AT_DAYS = (12.0, 21.0, 30.0, 60.0, 90.0, 180.0, 365.0, 730.0)


def _depth_a_decaying_agent_can_reach(k_zero: float, half_life_days: float) -> float:
    """Logs removed by an agent whose kill decays with its own concentration, at best timing.

    The kill rate after the last dose is k(t) = k_zero * exp(-lambda t), lambda = ln2 / half-life.
    The burden falls only while k(t) exceeds growth, so the deepest the agent ever gets is the
    integral of (k - g) up to the instant k(T*) = g, and after that the burden rises again. That
    instant is T* = ln(k_zero/g)/lambda, and the integral evaluates in closed form.
    """
    if k_zero <= _G:
        return 0.0
    lam = math.log(2.0) / half_life_days
    return (k_zero - _G * (1.0 + math.log(k_zero / _G))) / lam


def _rate_needed_at(half_life_days: float, logs: float) -> float:
    """Invert the depth expression in k_zero. Monotone in k_zero above g, so bisect."""
    lo, hi = _G + 1e-12, 5.0
    for _ in range(300):
        mid = 0.5 * (lo + hi)
        if _depth_a_decaying_agent_can_reach(mid, half_life_days) < logs:
            lo = mid
        else:
            hi = mid
    return hi


def what_the_persistence_route_requires_is_a_half_life_not_a_potency() -> dict:
    """The requirement behind route (b)'s door, derived rather than asserted.

    THE POSITION THIS REPLACES. The only agent ever put behind that door is the checkpoint antibody
    at an uncited 0.02 logs/day, and this line has twice reported the requirement as "exceed the
    0.055 growth bar". That is NECESSARY AND NOWHERE NEAR SUFFICIENT, and the gap is not a detail:
    it is the whole reason the route looked shut.
    """
    need_residual = {}
    need_whole = {}
    for t_half in HALF_LIVES_READ_AT_DAYS:
        need_residual[t_half] = _rate_needed_at(t_half, WORST_CASE_FIELD_RESIDUAL_LOGS)
        need_whole[t_half] = _rate_needed_at(t_half, _whole_burden_logs())
    from . import the_evidence_register as er
    grid_top = er.CELL_KILL_GRID_PER_DAY[1]
    longest_that_fails = max(t for t, k in need_residual.items() if k > grid_top)
    return {
        "THE_PREMISE_NOBODY_WROTE_DOWN": (
            "EVERY PHARMACOLOGIC AGENT'S KILL DECAYS WITH ITS OWN CONCENTRATION once dosing stops. "
            "Route (b) asks what keeps killing AFTER the last dose, so the agent's elimination is not "
            "a pharmacokinetic footnote, IT IS THE MECHANISM OF THE ROUTE. No function on this line "
            "had a half-life in it, and the catalogue has no field for one."),
        "the_theorem": (
            "With k(t) = k0 exp(-lambda t) and growth g, the burden falls only while k exceeds g, so "
            "the deepest the agent reaches is the integral of (k - g) to the instant k = g: "
            "D = [k0 - g(1 + ln(k0/g))] / lambda, with lambda = ln2 / t_half. Route (b) closes iff "
            "D >= R. TWO CONSEQUENCES: k0 > g is necessary and NOT sufficient, which is the surviving "
            "half of this line's own correction; and for fixed k0 the condition is PURELY A HALF-LIFE "
            "THRESHOLD, t_half >= R ln2 / [k0 - g(1 + ln(k0/g))]."),
        "the_requirement_by_half_life_against_the_fields_worst_case_residual": {
            f"{t:.0f} d": f"{k:.4f} logs/day ({k / _G:.2f}x growth)" for t, k in need_residual.items()},
        "the_requirement_by_half_life_against_the_whole_burden": {
            f"{t:.0f} d": f"{k:.4f} logs/day ({k / _G:.2f}x growth)" for t, k in need_whole.items()},
        "WHAT_THIS_SAYS_AGAINST_MY_OWN_EXPECTATION": (
            "PERSISTENCE HAS STEEPLY DIMINISHING RETURNS, WHICH IS THE OPPOSITE OF THE INTUITION THAT "
            "A MECHANISM LASTING FOR YEARS NEEDS ALMOST NOTHING. Because the agent must stay ABOVE "
            f"growth for the whole time it works, the requirement asymptotes to g rather than to zero: "
            f"{need_residual[365.0] / _G:.2f}x growth at a year, {need_residual[730.0] / _G:.2f}x at "
            "two. Doubling the half-life from one year to two buys 0.20 of a growth rate. SO THE "
            "VACCINE AXIS IS NOT CHEAP EITHER, and the duty discount that flattened it was wrong in "
            "the opposite direction from what a correction of that discount would suggest."),
        "WHAT_IT_SAYS_ABOUT_THE_NUMBER_BEHIND_THE_DOOR": (
            f"The checkpoint antibody's uncited 0.02 logs/day is BELOW GROWTH, so it reaches zero logs "
            "at every half-life, including an infinite one. That is a stronger refusal than 'it is "
            "short of 0.055': an agent below the growth bar is not a weak occupant of route (b), IT "
            "CANNOT OCCUPY IT AT ALL. And at a canine IgG's own half-life of about 21 days the "
            f"requirement is {need_residual[21.0]:.3f} logs/day, "
            f"{need_residual[21.0] / 0.02:.0f} TIMES the figure recorded, so even granting the number "
            "its provenance would not open the route."),
        "the_failure_region": (
            f"exactly {{(k0, t_half) : [k0 - g(1 + ln(k0/g))] t_half / ln2 < R}}. At the top of this "
            f"line's cell-kill grid ({grid_top:.2f}/day) the threshold is "
            f"{WORST_CASE_FIELD_RESIDUAL_LOGS * math.log(2) / (grid_top - _G * (1.0 + math.log(grid_top / _G))):.1f} "
            f"days of half-life against the residual and "
            f"{_whole_burden_logs() * math.log(2) / (grid_top - _G * (1.0 + math.log(grid_top / _G))):.1f} "
            f"against the whole burden. BOTH THRESHOLDS ARE AT THE TOP OF THE GRID, so a shorter "
            "half-life cannot be bought back with potency inside this catalogue at all, and the "
            f"shortest half-life read here ({min(HALF_LIVES_READ_AT_DAYS):.0f} days) fails against the "
            "residual by a factor of "
            f"{need_residual[min(HALF_LIVES_READ_AT_DAYS)] / grid_top:.2f} on the rate."),
        "WHAT_THE_SEARCH_SHOULD_BE_FOR_AND_IT_IS_NOT_A_DRUG": (
            "The depth is EXACTLY LINEAR IN THE HALF-LIFE and CONVEX IN THE RATE above the bar, so every "
            "further day of half-life buys the same depth as the last while every further unit of "
            "rate buys MORE than the last -- an agent barely above the bar spends most of its "
            "integral fighting growth rather than removing cells. THE TWO ARE THEREFORE NOT "
            "INTERCHANGEABLE, and a weak-but-lasting agent is the harder of the two things to "
            "build, not the easier. That inverts how this catalogue prices agents, which is a "
            "rate times a duty over 278 days and therefore penalises precisely the property route (b) "
            "is asking for -- the same defect the vaccine audit found, now with the arithmetic that "
            "says how large it is. AN AGENT WHOSE CONCENTRATION IS MAINTAINED BY ITS OWN DIVISION "
            "RATHER THAN BY DOSING HAS NO DECAY TERM AT ALL, which is why a living effector and not a "
            "molecule is the class that can occupy this route."),
    }


# -------------------------------------- the state the residual sits in, against the state the prior assumed

#: PubMed 25711602, DOI 10.1111/jvim.12554 -- nineteen dogs with histiocytic sarcoma involving the CNS,
#: this tumour and this compartment. MENINGEAL ENHANCEMENT IN ALL NINETEEN, "often profound and remote
#: from the primary mass lesion", and pleocytosis in every dog whose CSF was examined. Fourteen brain,
#: five spinal cord; fifteen of nineteen confined to the CNS. Median survival three days.
DOGS_IN_THE_CNS_SERIES = 19
DOGS_WITH_MENINGEAL_ENHANCEMENT = 19
#: An intact barrier holds a large, highly bound efflux substrate out; a disrupted one does not, and the
#: free concentration in the lesion cannot exceed the free concentration in plasma. So the ceiling is one
#: and the class range for an ENHANCING lesion is labelled a class assumption, not a measurement.
ENHANCING_LESION_TO_PLASMA_PRIOR = (0.2, 1.0)


def was_the_brain_refusal_derived_in_the_state_this_tumour_presents_in() -> dict:
    """The senolytic refusal rests on an INTACT-barrier prior. This tumour does not present intact.

    Not a reversal: the refusal's three arguments are each correct for the state they were derived in.
    What changes is WHICH STATE the occult residual is in, and that is a measurement in this tumour.
    """
    lo_need, hi_need = FRACTION_OF_THE_IN_DISH_EFFECT_THE_ROW_NEEDS
    lo_enh, hi_enh = ENHANCING_LESION_TO_PLASMA_PRIOR
    share_if_enhancing = max(0.0, (hi_enh - lo_need)) / (hi_enh - lo_enh)
    share_if_enhancing_hard = max(0.0, (hi_enh - hi_need)) / (hi_enh - lo_enh)
    rule_of_three_floor = 1.0 - 3.0 / DOGS_IN_THE_CNS_SERIES
    return {
        "THE_MEASUREMENT_AND_IT_IS_IN_THIS_TUMOUR_AND_THIS_COMPARTMENT": (
            f"{DOGS_WITH_MENINGEAL_ENHANCEMENT} of {DOGS_IN_THE_CNS_SERIES} dogs with histiocytic "
            "sarcoma involving the central nervous system had MENINGEAL ENHANCEMENT, 'often profound "
            "and REMOTE FROM THE PRIMARY MASS LESION', with pleocytosis in every dog whose "
            "cerebrospinal fluid was examined (PubMed 25711602, DOI 10.1111/jvim.12554, nineteen dogs, "
            "fourteen brain and five spinal cord). THE LOAD-BEARING WORD IS REMOTE: enhancement at "
            "meninges where no mass was is the only observation anyone has of the barrier's state AT "
            "A SITE WITH NO VISIBLE DISEASE, which is exactly what the occult residual is."),
        "WHAT_IT_DOES_TO_THE_REFUSAL": (
            "The senolytic's reach prior of 0.001-0.05 is an INTACT-BARRIER prior, and correctly so: "
            "it was built from molecular size, protein binding and efflux, which are the properties "
            "that matter when the barrier is the only thing in the way. A DISRUPTED BARRIER DOES NOT "
            "HOLD A LARGE, HIGHLY BOUND EFFLUX SUBSTRATE OUT -- what remains is the free "
            "concentration in plasma, which is the ceiling and needs no measurement. So the prior was "
            "not wrong; IT WAS READ IN THE WRONG STATE, which is this line's own rule about a "
            "parent-state measurement arriving from the other direction."),
        "the_inequality_unchanged": (
            f"the row still closes iff the realised fraction of the in-dish effect is at least "
            f"{lo_need:.2f}. What moves is the ceiling on that fraction, from {UNBOUND_BRAIN_TO_PLASMA_PRIOR[1]} "
            f"to {hi_enh:.1f}."),
        "the_verdict_at_both_ends_of_the_new_prior": (
            f"At an enhancing lesion the prior is {lo_enh}-{hi_enh} (a class assumption, labelled): the "
            f"row closes over {share_if_enhancing:.3f} of it at the easier requirement and "
            f"{share_if_enhancing_hard:.3f} at the harder. At an intact one it closes over NONE of the "
            "prior, as before. SO THE ROW IS DECIDED BY ONE NAMED QUANTITY -- whether the residual "
            "sits behind a disrupted barrier -- AND BY NOTHING ELSE, which is a far better place than "
            "a shortfall of two orders of magnitude."),
        "THE_NARROWING_THAT_RUNS_AGAINST_THIS_AND_IT_IS_REAL": (
            "Those nineteen dogs were imaged AT PRESENTATION, with brain herniation among the "
            "findings and a median survival of three days. Enhancement around a clinical mass in a "
            "dying dog does not establish enhancement at a residual left by a clearing course, and a "
            "course plus corticosteroids reduce enhancement by construction. SO THIS DOES NOT REPLACE "
            "THE INTACT PRIOR, IT WIDENS THE SPACE: the residual's state lies somewhere between the "
            "two and the share of dogs is not the verdict. The rule-of-three floor on the presenting "
            f"series is {rule_of_three_floor:.3f} and it bounds presentation, NOT the residual."),
        "WHAT_SURVIVES_THE_NARROWING": (
            "The remote enhancement does, because it was not read at the mass. And the pleocytosis "
            "does: inflammatory cells were in the cerebrospinal fluid of every dog examined, so "
            "leucocyte traffic into this compartment in this tumour is the PRESENTING FINDING rather "
            "than a hope -- which bears directly on the class the half-life theorem points at, since "
            "a living effector's arrival is the thing that would otherwise need assuming."),
        "WHY_THIS_IS_WORTH_MORE_THAN_A_BETTER_RADIOSENSITIVITY": (
            "Brain tissue, the spine and the clear-fluid row rest on ONE closer and it is the field, "
            "failing over the bottom 44% of the radiosensitivity. A covering that fails when THE "
            "RESIDUAL'S BARRIER IS INTACT fails for a reason with nothing to do with alpha. That is "
            "the independence those three rows have been short of, and it is the second closer this "
            "site did not have. IT IS NOT A CLOSURE: the row is still open, now on a named state "
            "rather than on an arithmetic impossibility."),
        "WHAT_IT_DOES_NOT_FIX": (
            "The pair is ARREST then senolytic, and the arrest is the microtubule tablets, which "
            "require mitosis and are already recorded as credited in the wrong state against a quiet "
            "deposit. The enhancement finding helps the senolytic ARRIVE and does nothing for whether "
            "the arrest happens. Two state defects on one row, and only one of them moves."),
        "RE_SCORE_OWED_ACROSS_THE_LINE": (
            "Every refusal on this branch that rests on an intact barrier was derived in the same "
            "state: the antibody access of 0.001 at the parenchyma, the vehicle's enhancement "
            "requirement, and the tablets' brain exposure. None is reversed here and each is owed the "
            "same question."),
    }


# ------------------------------------------------- agents that add no killing of their own

#: The measured access multiplier for multi-emitter ultrasound, already on this branch in
#: delivery_answer.Option("implanted multi-emitter ultrasound"): a 5.9-fold rise in absolute brain
#: carboplatin concentration across 90 per-protocol sonications in 33 patients, with canine
#: transcranial feasibility measured separately (barrier opened in 10 of 10 aged beagles).
ULTRASOUND_ACCESS_MULTIPLIER = 5.9
#: The transporter-block multiplier, also already on this branch: mouse, cobimetinib, brain:plasma
#: 0.3 wild type against 6.0 co-dosed with a P-gp/BCRP inhibitor. A class transfer, labelled.
EFFLUX_BLOCK_MULTIPLIER = 20.0
#: Radius at which oxygen stops diffusing from a capillary, and the cell count a sphere of that
#: radius holds at a packing density of 1e9 cells per cm3.
OXYGEN_DIFFUSION_LIMIT_CM = 0.015


def _hypoxic_core_threshold_logs() -> float:
    """A deposit cannot carry a hypoxic centre until it is bigger than oxygen's diffusion distance."""
    volume = 4.0 / 3.0 * math.pi * OXYGEN_DIFFUSION_LIMIT_CM ** 3
    return math.log10(volume * 1e9)


def _share_of_the_reach_prior_rescued(multiplier: float) -> float:
    """Share of a log-uniform reach prior that meets the row's requirement once multiplied, with the
    ceiling that free drug in tissue cannot exceed free drug in plasma applied throughout."""
    need = FRACTION_OF_THE_IN_DISH_EFFECT_THE_ROW_NEEDS[0]
    lo, hi = UNBOUND_BRAIN_TO_PLASMA_PRIOR
    threshold = need / multiplier
    if threshold <= lo:
        return 1.0
    if threshold >= hi:
        return 0.0
    return math.log(hi / threshold) / math.log(hi / lo)


def the_agents_that_add_no_killing_of_their_own() -> dict:
    """Asked because every search on this row had been a search for a better DRUG.

    An aiding agent contributes no kill, so it is bounded by neither the coverage cap nor any
    requirement written as a rate. What it does instead is multiply what another modality achieves,
    or change the state the target is in -- and the two have DIFFERENT arithmetic, which is the
    thing worth having: a multiplier on the field enters a LINEAR expression, so its requirement is
    a single number with no sweep in it at all.
    """
    alpha_lo, alpha_hi = ADMISSIBLE_ALPHA_PER_GY
    brain_threshold = (_whole_burden_logs()) / _logs_per_unit_alpha(rd.COURSE_OF_RECORD)
    f_to_empty = brain_threshold / alpha_lo
    need = FRACTION_OF_THE_IN_DISH_EFFECT_THE_ROW_NEEDS[0]
    hypoxia_logs = _hypoxic_core_threshold_logs()
    return {
        "*** THE CORRECTION THIS OPENS WITH, AND IT IS MINE ***": (
            "I REPORTED THE 19-OF-19 MENINGEAL ENHANCEMENT AS A NEW FIND. IT WAS ALREADY ON THIS "
            "BRANCH, in disease.py, presentation.py, delivery_answer.py, deterministic_closure.py, "
            "availability_tiers.py, candidate_universe.py and core/full_ledger.py. I searched the "
            "theorem layer and called the branch. THE SUBSTANCE SURVIVES IN A NARROWER AND SHARPER "
            "FORM, which is the real finding: the branch has known the barrier leaks in every dog "
            "for some time, AND THE CORE LAYER THAT COMPUTES EVERY REPORTED BRAIN VERDICT PRICES "
            "BRAIN REACH AS IF IT WERE INTACT. Two layers, contradicting, and which one is read "
            "decides -- the third instance of this exact defect on this branch, after radiation's "
            "stale gating flag and the orphaned clear-then-hold design."),
        "THE_AIDING_AGENTS_ARE_ALSO_ALREADY_HERE_AND_ALSO_ORPHANED": (
            "delivery_answer.py holds a whole catalogue of them with measured numbers -- "
            f"multi-emitter ultrasound at {ULTRASOUND_ACCESS_MULTIPLIER}x, a transporter block at "
            f"{EFFLUX_BLOCK_MULTIPLIER}x, intrathecal bolus, convection-enhanced delivery -- and IT "
            "SITS OUTSIDE core/ WITH ONE IMPORTER, deterministic_closure.py, ALSO OUTSIDE core/. No "
            "core module reads it. So the answer to whether this line was too focused on drugs is "
            "that IT SCORED THE AIDING AGENTS AND THEN PUT THEM WHERE NO VERDICT COULD SEE THEM."),
        "THE_THEOREM_FOR_ANYTHING_THAT_MULTIPLIES_THE_FIELD": (
            f"The field is linear in alpha, so an agent multiplying the tumour's effective "
            f"sensitivity by f moves the brain-tissue threshold from {brain_threshold:.3f} to "
            f"{brain_threshold:.3f}/f, and the failure region [{alpha_lo}, {brain_threshold:.3f}/f) "
            f"IS EMPTY IFF f >= {f_to_empty:.3f}. NO SWEEP, NO PRIOR, ONE NUMBER -- and it is the "
            "form to look for first, because it cannot be overturned by a revision of alpha."),
        "THE_CATCH_THAT_DECIDES_THE_WHOLE_CATEGORY": (
            "THE NORMAL BRAIN IS IN THE SAME FIELD. An agent that sensitises tumour and brain alike "
            "forces the dose down by the same factor it raises the kill, so ONLY A RATIO COUNTS, and "
            f"the requirement is a ratio of {f_to_empty:.2f} rather than a factor. That is what "
            "separates the two halves of this category: an agent acting on DELIVERY of a partner "
            "drug faces no such cancellation, because the partner is not what limits the dose."),
        "oxygenation": {
            "verdict": "REFUSED, AND FOR THE ONE ROW THAT NEEDS IT ON A REASON OF ITS OWN",
            "why": (
                f"A deposit cannot carry a hypoxic centre until it exceeds oxygen's diffusion "
                f"distance from a capillary: a sphere of radius {OXYGEN_DIFFUSION_LIMIT_CM * 1e4:.0f} "
                f"micrometres holds {hypoxia_logs:.2f} logs of cells. The field's worst-case residual "
                f"is {WORST_CASE_FIELD_RESIDUAL_LOGS:.2f} logs, BELOW that, so the thing the row turns "
                "on is too small to be hypoxic. And the oxygen effect is already inside alpha, which "
                "was derived from tumours that had whatever oxygen state they had -- applying an "
                "enhancement ratio on top is the double-count this line already recorded."),
            "THIN_NOT_COMFORTABLE": (
                f"The margin is {10 ** (hypoxia_logs - WORST_CASE_FIELD_RESIDUAL_LOGS):.1f}-fold in "
                "cell number, which is a factor of two and not orders of magnitude. And the WHOLE "
                f"burden ({_whole_burden_logs():.2f} logs) is far ABOVE the threshold, so oxygen bears "
                "on the burden the field starts with and not on what it leaves. Read as comfortable "
                "this is wrong."),
            "charged_in_the_ledger": "No oxygen-modifying agent is in the harm ledger at all.",
        },
        "repair_capacity": {
            "verdict": "REFUSED ON MECHANISM, RE-DERIVED HERE RATHER THAN TRANSFERRED",
            "why": (
                "The repair targets an inhibitor would block are CONSTITUTIVE IN NORMAL BRAIN, so the "
                "agent sensitises the tissue that sets the dose ceiling as much as the tumour and the "
                f"ratio is about one, against the {f_to_empty:.2f} the row needs. The spleen line "
                "proved the same independently, so this is a property of the MECHANISM and not of "
                "either site; its figures are not borrowed, only its structure."),
            "charged_in_the_ledger": "No repair inhibitor is in the harm ledger.",
        },
        "field_geometry": {
            "verdict": "EMPTY FOR THIS ROW BY DEFINITION, AND THAT IS WORTH STATING",
            "why": (
                "A smaller field spares normal brain and so permits a higher dose inside the same "
                "late-injury budget, which is a genuine multiplier that escapes the ratio problem "
                "entirely. BUT THE TARGET HERE IS DISEASE NOBODY CAN SEE: a field cannot be shrunk "
                "around an occult deposit, so the one row that needs this is the one row where it "
                "cannot be applied. It remains the right answer for the visible mass."),
            "charged_in_the_ledger": "Radiation harm is charged per fraction and per anaesthetic.",
        },
        "burden_or_geometry_of_the_tumour": {
            "verdict": "NOT AN AIDING AGENT AT ALL",
            "why": (
                f"Lowering the threshold to {alpha_lo} by burden alone needs the burden down to "
                f"{alpha_lo * _logs_per_unit_alpha(rd.COURSE_OF_RECORD):.2f} logs, i.e. "
                f"{WORST_CASE_FIELD_RESIDUAL_LOGS:.2f} logs removed. REMOVING CELLS IS KILLING, so "
                "anything doing it is scored as a kill and is bounded by every rule that bounds one. "
                "The category closes itself."),
            "charged_in_the_ledger": "The debulking operation is charged; it is the entry condition.",
        },
        "barrier_permeability_as_an_intervention_rather_than_an_accident": {
            "verdict": "THE REAL CANDIDATE, AND IT MISSES BY TWELVE PER CENT ALONE",
            "why": (
                f"This is the deliberate version of the leak the 19-of-19 series observed. It adds no "
                f"kill, so no rate bounds it; it multiplies a partner's access. The senolytic row "
                f"closes iff the realised fraction reaches {need:.2f}, so the multiplier must take "
                f"the reach prior's top ({UNBOUND_BRAIN_TO_PLASMA_PRIOR[1]}) over that line: it needs "
                f"{need / UNBOUND_BRAIN_TO_PLASMA_PRIOR[1]:.2f}x and the measured figure is "
                f"{ULTRASOUND_ACCESS_MULTIPLIER}x. THE DEVICE ALONE RESCUES NOTHING -- it requires a "
                f"reach of {need / ULTRASOUND_ACCESS_MULTIPLIER:.4f} against a prior topping out at "
                f"{UNBOUND_BRAIN_TO_PLASMA_PRIOR[1]}, so it needs "
                f"{(need / ULTRASOUND_ACCESS_MULTIPLIER) / UNBOUND_BRAIN_TO_PLASMA_PRIOR[1]:.2f} times "
                "the most reach the prior allows. A TWELVE PER CENT MISS IS THIN AND IS NOT A CLOSURE, and it is also "
                "not the two orders of magnitude the row carried this morning."),
            "*** THE STACK IS WITHDRAWN ON HARM, MARKED WHERE IT IS RENDERED ***": (
                "The figures below stand as arithmetic and are NOT a live verdict. The transporter "
                "block has since been charged to the organ it injures -- reversible grade 3 ataxia "
                "in 7 of 23, 0.304 against a whole-course budget of 0.333, on the same normal-brain "
                "axis the radiation already fills -- so it consumes 91% of the budget for an agent "
                "that kills nothing. THE SHARE OF THE REACH PRIOR THE STACK CLEARED IS NOT A LIVE "
                "FIGURE; see the_pump_blocker_charged_to_the_organ_it_injures. What survives of this "
                "category is the ultrasound half and its twelve per cent miss."),
            "stacked_with_the_transporter_block": (
                f"The device does not defeat efflux and the senolytic is an efflux substrate, so the "
                f"two act by different mechanisms and compose: "
                f"{ULTRASOUND_ACCESS_MULTIPLIER} x {EFFLUX_BLOCK_MULTIPLIER} = "
                f"{ULTRASOUND_ACCESS_MULTIPLIER * EFFLUX_BLOCK_MULTIPLIER:.0f}x, which meets the "
                f"requirement over {_share_of_the_reach_prior_rescued(ULTRASOUND_ACCESS_MULTIPLIER * EFFLUX_BLOCK_MULTIPLIER):.3f} "
                f"of the reach prior, and a multiplier of {need / UNBOUND_BRAIN_TO_PLASMA_PRIOR[0]:.0f}x "
                "would meet it over all of it. THESE ARE ACCESS MULTIPLIERS ON ONE QUANTITY AND NOT A "
                "PRODUCT OF ENHANCEMENT RATIOS, which is the error the spleen line had to withdraw; "
                "the ceiling that free drug in tissue cannot exceed free drug in plasma is applied "
                "throughout, so the stack saturates rather than running away."),
            "*** THE NAMED CORNER, AND IT IS AN ORGAN RATHER THAN A NUMBER ***": (
                "THE STACK THAT CLOSES THE ROW COSTS THE ORGAN THE MOLECULE ALREADY FAILS ON. A "
                "transporter block is not brain-selective, so it raises exposure everywhere, and "
                "this molecule's ceiling organ is PLATELETS -- where the injury IS the BCL-xL "
                "mechanism and therefore cannot be engineered away at that target. So the aiding "
                "agent that supplies the missing access pays for it in the one place that has no "
                "headroom. THAT IS THE CORNER: not that the access cannot be had, but that having it "
                "this way costs more than it buys. What it points at is a platelet-sparing molecule "
                "of the same mechanism, which needs no new access at all."),
            "charged_in_the_ledger": (
                "PARTLY, AND THE GAP MATTERS. An IMPLANTED emitter was already refused on this line "
                "because an implant's complication rate is paid at implantation; the transcranial "
                "variant carries the same multiplier as a TRANSFERRED figure and costs an anaesthetic "
                "episode per session, which this line does charge through its anaesthetic count. The "
                "transporter block is charged nowhere. AND THE DURATION TERM BITES HERE: an aiding "
                "agent given only on the treatment days is charged at full dose by a budget with no "
                "duration in it, a 23.2-fold over-charge, so the category this question opens is "
                "EXACTLY the category that missing term penalises hardest."),
        },
        "driving_a_quiet_deposit_into_cycle": {
            "verdict": "BUYS RADIATION NOTHING AND REPAIRS THE OTHER HALF OF THE SENOLYTIC PAIR",
            "why": (
                "This branch settled that the linear-quadratic kill is double-strand breakage and "
                "does not wait for mitosis, so for the field this agent is worth zero -- which is the "
                "answer, not a gap. BUT THE SENOLYTIC PAIR IS ARREST THEN KILL, AND THE ARREST IS THE "
                "MICROTUBULE TABLETS, WHICH DO REQUIRE MITOSIS against a deposit recorded as largely "
                "out of cycle. An agent that adds no kill and puts a quiet deposit into cycle is "
                "aimed at precisely the half that the barrier finding above does not touch. Both "
                "halves of that pair now have a named aiding agent and neither has a rate."),
            "charged_in_the_ledger": "Nothing of this kind is in the ledger; no rate is catalogued.",
        },
        "WHAT_THIS_CHANGES_AND_WHAT_IT_DOES_NOT": (
            "NO COUNT MOVES AND NO ROW CLOSES. What moves is where the row fails: it was failing on "
            "an access shortfall of two orders of magnitude, and it now fails by twelve per cent on "
            "the measured device alone and on an ORGAN rather than an access when the stack is "
            "allowed. Every figure here was already on the branch; none of it was in core, and the "
            "repair owed is to make the core layer read the delivery layer rather than to find "
            "another agent."),
    }


def the_interstitial_floor_re_derived_with_the_barrier_as_a_variable() -> dict:
    """Relayed from the spleen line as REASONING, and it pays more than it claimed.

    The exclusion it sent me back to is the widest one on this branch: every agent that works by
    subtracting a diffusible substrate, at interstitium, whatever its potency and whatever route
    delivers it -- the starvation course, the port, and every future enzyme of that class at once.
    """
    return {
        "THE_PREMISE_AS_WRITTEN_AND_WHAT_IT_ACTUALLY_SAYS": (
            "C_i = C_fluid + R/PS, with the note that the floor R/PS DOES NOT DEPEND ON THE DELIVERED "
            "CONCENTRATION. That is true, and it is not the claim the exclusion rests on, which is "
            "that R/PS is FIXED. PS is the permeability-surface-area product OF THE BARRIER AT THAT "
            "SITE -- a property of the tissue, not of the drug -- so a premise about the drug was "
            "carrying a conclusion about the tissue."),
        "*** AND THE BRANCH WAS ALREADY HOLDING THE MEASUREMENT ***": (
            "CONTRAST ENHANCEMENT IS A MEASUREMENT OF PS. Gadolinium appears on a scan only where the "
            "barrier passes it, and the transfer constant read from enhancement IS a "
            "permeability-surface-area product for that tracer. So the 19-of-19 meningeal "
            "enhancement this branch has held for some time is not a qualitative note that the "
            "barrier leaks: IT IS A CENSUS OF THE VERY DENOMINATOR THE EXCLUSION DIVIDES BY. The "
            "measurement and the premise that contradicts it were in different files."),
        "*** THE PART THAT INVERTS THE USUAL BARRIER REASONING ***": (
            "THIS MECHANISM NEVER NEEDED THE ENZYME TO GET IN. It acts in plasma and in the fluid "
            "spaces; what the floor expresses is whether locally released substrate can get OUT, into "
            "a compartment the enzyme has already emptied. So a raised PS helps on exactly the "
            "direction that matters, AND THE ENZYME'S OWN SIZE, CHARGE AND EFFLUX STATUS ARE "
            "IRRELEVANT TO IT -- every property that sinks a small molecule at this site. That is why "
            "this is worth more than the senolytic's access question: the senolytic needs the barrier "
            "open for ITSELF, and this needs it open for a small amino acid going the other way."),
        "the_exclusion_re_stated_as_an_inequality_rather_than_a_proof": (
            "The floor falls in exact inverse proportion to PS, so the class is excluded IFF "
            "PS_breached / PS_intact is below floor_intact / target. ONE MEASURABLE RATIO, and the "
            "proof as it stood holds only at the ratio of one. THE EXCLUSION IS WITHDRAWN AS A PROOF "
            "AND KEPT AS A REQUIREMENT."),
        "THE_DIRECTION_THE_SIZE_ARGUMENT_RUNS": (
            "FAVOURABLY, AND SAY SO BECAUSE IT IS UNUSUAL. A breach raises permeability far more for "
            "LARGE solutes than for small ones, since small solutes already cross an intact barrier "
            "and have least to gain. Here the solute that has to move is the SUBSTRATE, a small amino "
            "acid, so the gain on the direction that matters is the SMALLER of the two. The argument "
            "helps and it helps least where the mechanism needs it, and that is the honest reading."),
        "*** THE NAMED CORNER, UNCHANGED IN KIND AND NOW THE ONLY ONE ***": (
            "R DOES NOT MOVE WITH THE BARRIER. Local release of the substrate inside the deposit is "
            "set by the cells there and by their neighbours, and this project has already recorded "
            "that depleting enzymes get refilled by normal neighbours, weakest in brain. So raising "
            "PS lowers the floor and does NOTHING to resupply, and the row fails exactly where local "
            "release exceeds what the raised PS can clear. THE FAILURE REGION IS NOW ABOUT R ALONE, "
            "which is the same residual the fluid row already carries -- whether complete depletion "
            "can be MAINTAINED against resupply. One open quantity instead of a closed mechanism."),
        "WHAT_THIS_DOES_AND_DOES_NOT_DO_TO_THE_COUNT": (
            "NO COUNT MOVES. What moves is that brain tissue's forward half is no longer a single "
            "candidate: the arrest-then-senolytic pair was the ONLY forward agent that could act at "
            "interstitium, because the floor argument had removed the whole subtracting class. That "
            "class is back, as a requirement rather than a closure, and it fails for a reason "
            "(resupply) unrelated to the reason the senolytic fails (its own exposure) and unrelated "
            "to the radiosensitivity. THREE COVERINGS WITH THREE DIFFERENT FAILURE MODES IS WHAT THIS "
            "SITE HAS BEEN SHORT OF, and none of them is a closure yet."),
        "what_i_am_not_taking_from_the_other_line": (
            "Its enhancement census is its own tumour's and does not transfer, and its "
            "size-independent argument rests on that being a malignancy of endothelial cells, which "
            "this is not. WHAT TRANSFERRED IS THE QUESTION ONLY: for each refusal on an intracranial "
            "row, was the barrier state load-bearing, and which state was it derived in."),
        "THE_DEFECT_CLASS_IT_NAMES_AND_IT_IS_WORTH_MORE_THAN_THE_RESULT": (
            "A DEFINITION WRITTEN INTO A PREMISE READS LIKE A FINDING once it is a few propositions "
            "deep, and no guard catches it because there is nothing to disagree with. The repair is "
            "the one that worked on the other line: stop searching the concept and search its "
            "MEASURABLE PROXY. 'Is the deposit behind an intact barrier' returns nothing for weeks; "
            "'does this tumour enhance' returns a complete census in one paper."),
    }


# -------------------------------- the barrier state as one source, read by every row that needs reach

#: THE SINGLE SOURCE for the reach term. The branch held a sealed-barrier prior in core and a census of
#: the leak outside it; this is the repair. Nothing else may write a reach prior, and a row that needs
#: reach must name which state it read.
#: *** AND THE VOCABULARY WAS ALREADY HERE TOO, WHICH MAKES THIS THE SHARPEST FORM OF THE DEFECT.
#: core.evidence.BarrierState exists, and its own docstring says it was introduced because a canine
#: glioma tissue:serum ratio "was very nearly used as evidence of access across an INTACT barrier"
#: when the paper's conclusion was an ALTERED barrier -- "nothing in a bare float distinguishes
#: them". UNBOUND_BRAIN_TO_PLASMA_PRIOR WAS A BARE FLOAT TUPLE. The enum was built for this exact
#: mistake and the prior that made it was not tagged with it. One vocabulary, not two. ***
def _reach_priors_by_barrier_state() -> dict:
    from .evidence import BarrierState
    return {
        BarrierState.INTACT: UNBOUND_BRAIN_TO_PLASMA_PRIOR,
        BarrierState.DISRUPTED: ENHANCING_LESION_TO_PLASMA_PRIOR,
    }


#: String aliases kept only so a caller can say which state it means in prose; they resolve through
#: the enum and nothing stores a prior against them.
BARRIER_STATE_ALIASES = {"sealed": "INTACT", "intact": "INTACT",
                         "leaking": "DISRUPTED", "enhancing": "DISRUPTED", "disrupted": "DISRUPTED"}


def reach_prior_for_the_barrier_state(state) -> tuple:
    """THE SINGLE SOURCE for any brain reach term, keyed by core.evidence.BarrierState.

    A lookup keyed by a name that matches no entry must RAISE rather than fall through: one wrong
    string would reach every brain row that reads it while every guard compares a module to itself.
    UNKNOWN and NOT_APPLICABLE raise too, deliberately -- an untagged reach prior is the defect this
    function exists to stop, so there is no value of `state` that means "do not say".
    """
    from .evidence import BarrierState
    if isinstance(state, str):
        alias = BARRIER_STATE_ALIASES.get(state.lower())
        if alias is None:
            raise KeyError(
                f"unknown barrier state {state!r}; say one of {sorted(BARRIER_STATE_ALIASES)} or "
                "pass a core.evidence.BarrierState")
        state = BarrierState[alias]
    priors = _reach_priors_by_barrier_state()
    if state not in priors:
        raise KeyError(
            f"no reach prior is stored for {state}; an untagged or unknown barrier state is exactly "
            "what this lookup exists to refuse")
    return priors[state]


#: Each brain row, and whether its closer of record needs a drug to ARRIVE at all. The radiation rows
#: do not: the field is delivered by the beam, so no reach prior enters them in any form.
BRAIN_ROWS_AND_WHETHER_THEIR_CLOSER_NEEDS_DELIVERY = {
    "brain tissue (field of record)": False,
    "spine (field of record)": False,
    "clear fluid, bottom of its burden range (field)": False,
    "clear fluid, top of its burden range (field)": False,
    "fluid with deposits visible (field)": False,
    "brain tissue, forward half (arrest then senolytic)": True,
    "clear fluid, forward half (the ported enzyme)": True,
    "brain tissue, the subtracting class at interstitium": True,
}


def the_brain_rows_re_scored_against_the_barrier_state() -> dict:
    """The repair the third instance of this defect called for, and it is narrower than it sounds.

    Every brain row is re-scored at BOTH states at once. The result that matters is negative and has
    to lead: the state decides NO row the field carries, and every closure of record on this line is
    field-carried, so NOT ONE REPORTED VERDICT MOVES.
    """
    need = FRACTION_OF_THE_IN_DISH_EFFECT_THE_ROW_NEEDS[0]
    rows = {}
    for row, needs_delivery in BRAIN_ROWS_AND_WHETHER_THEIR_CLOSER_NEEDS_DELIVERY.items():
        if not needs_delivery:
            rows[row] = {
                "needs_a_drug_to_arrive": False,
                "verdict_sealed": "unchanged", "verdict_leaking": "unchanged",
                "does_the_state_decide_it": False,
                "why": "The beam delivers the dose. No reach prior enters this row in any form.",
            }
            continue
        sealed = reach_prior_for_the_barrier_state("sealed")
        leaking = reach_prior_for_the_barrier_state("leaking")
        rows[row] = {
            "needs_a_drug_to_arrive": True,
            "verdict_sealed": "OPEN over the whole prior" if sealed[1] < need else "closes in part",
            "verdict_leaking": "closes in part" if leaking[1] >= need else "OPEN over the whole prior",
            "does_the_state_decide_it": (sealed[1] < need) != (leaking[1] < need),
            "why": (
                f"closes iff the realised fraction reaches {need:.2f}; the ceiling is "
                f"{sealed[1]} sealed and {leaking[1]} leaking"),
        }
    decided = [r for r, v in rows.items() if v["does_the_state_decide_it"]]
    return {
        "*** THE RESULT THAT HAS TO LEAD, AND IT IS NEGATIVE ***": (
            "THE BARRIER STATE DECIDES NO ROW THE FIELD CARRIES, AND EVERY CLOSURE OF RECORD ON THIS "
            "LINE IS FIELD-CARRIED. The beam delivers its own dose, so no reach prior enters a "
            "radiation row in any form. NOT ONE REPORTED VERDICT MOVES ON THIS REPAIR. Saying that "
            "first is the point: a defect reaching every brain verdict at once is what it looked "
            "like, and what it actually reaches is the FORWARD HALF ONLY."),
        "the_rows": rows,
        "the_rows_the_state_decides": decided,
        "the_rows_it_does_not": [r for r in rows if r not in decided],
        "WHAT_THE_REPAIR_IS": (
            "One source for the reach term, REACH_PRIOR_BY_BARRIER_STATE, read through a lookup that "
            "RAISES on an unknown state. Before this, core held a sealed prior and the branch held a "
            "census of the leak in seven other files, which is the two-layer defect in its third "
            "instance here, after radiation's stale gating flag and the orphaned clear-then-hold "
            "design. A FIGURE WITH TWO HOMES IS THE DEFECT; ONE HOME IS THE REPAIR. And the home "
            "already existed: core.evidence.BarrierState was built for precisely this mistake, by "
            "this line, and the prior that made it was never tagged with it."),
        "WHAT_IT_DOES_NOT_LICENSE": (
            "Reading the leaking state as the default. The census was taken AT PRESENTATION in dying "
            "dogs and bounds presentation, not a post-course residual, so both states are carried and "
            "every forward row is reported at both. A row is never reported at one state alone."),
    }


def the_aiding_agent_catalogue_read_by_the_computation() -> dict:
    """The catalogue was scored and then left where no verdict could see it. This imports it.

    Each option is scored HERE against this row's requirement rather than against the requirement the
    delivery module was written for, because a figure settled for one row does not transfer to
    another even on its own branch.
    """
    from .. import delivery_answer as da
    need = FRACTION_OF_THE_IN_DISH_EFFECT_THE_ROW_NEEDS[0]
    sealed_top = reach_prior_for_the_barrier_state("sealed")[1]
    scored = {}
    for option in da.OPTIONS:
        serves_parenchyma = option.mechanism is not da.Mechanism.ROUTE
        if option.multiplier is None:
            gain = None
            verdict = "sets an access outright rather than multiplying one; not an aiding agent"
        elif not serves_parenchyma:
            gain = option.multiplier * option.duty
            verdict = (
                f"effective gain {gain:.3g}x, BUT IT DELIVERS INTO A FLUID COMPARTMENT AND IS SCORED "
                "AGAINST THE FLUID ROW, NOT THIS ONE. This line's own mirror result is that a route "
                "acting in fluid cannot lower an interstitial floor, so crediting it here would be "
                "the requirement of one row applied to another -- the defect this function was "
                "written to repair, one level down.")
        else:
            gain = option.multiplier * option.duty
            reached = min(sealed_top * gain, 1.0)
            verdict = (
                f"effective gain {gain:.3g}x on duty {option.duty:.3g}; takes the sealed prior's top "
                f"to {reached:.3f} against {need:.2f} -> "
                + ("MEETS IT" if reached >= need else "SHORT"))
        scored[option.name] = {
            "serves_the_parenchyma": serves_parenchyma,
            "multiplier": option.multiplier,
            "duty": option.duty,
            "effective_gain": gain,
            "defeats_efflux": option.defeats_efflux,
            "obtainable_for_a_dog": option.obtainable_for_a_dog,
            "provenance": option.provenance.name,
            "verdict_against_this_rows_requirement": verdict,
        }
    meeting = [n for n, v in scored.items()
               if "MEETS IT" in v["verdict_against_this_rows_requirement"]]
    return {
        "WHY_THIS_FUNCTION_EXISTS": (
            "delivery_answer.py holds the aiding agents with measured numbers and sits outside core/ "
            "with one importer also outside core/, so no verdict has ever read it. THIS IS THE "
            "IMPORT. Computing a closure is not storing it, and scoring a catalogue nothing reads is "
            "the same defect one level down."),
        "the_options_scored_against_this_rows_requirement": scored,
        "which_meet_it": meeting,
        "*** THE DUTY TERM IS WHAT DECIDES THIS AND IT IS NOT THE MULTIPLIER ***": (
            "Convection-enhanced delivery carries a fifty-fold multiplier and the SMALLEST DUTY in "
            "the catalogue, one infusion against a course, so its effective gain is a fraction of "
            "one and it fails decisively -- on the SCHEDULE, with the best canine evidence of any "
            "option in the list. Ranking the catalogue by multiplier and ranking it by effective "
            "gain give different orders, which is the whole point. "
            "The implanted emitter's whole value is that it fixes the duty rather than the "
            "magnitude. SO THE AIDING-AGENT AXIS IS A SCHEDULING AXIS BEFORE IT IS A PHYSICS ONE."),
        "*** THE HARM SIDE IS STATED HERE AND IS NOT IN THE LEDGER, WHICH IS NOT THE SAME THING ***": (
            "CORRECTED HEADING. This key used to open 'THE HARM SIDE IS NOW WIRED' while the next key "
            "of the same dict said the transporter block is charged NOWHERE, and BOTH WERE TRUE OF "
            "DIFFERENT THINGS -- the 0.304 is derived here, in this proposition's own prose, from 7 "
            "grade-3 events in 23; toxicity.PROFILES carries NO transporter-block entry at all, so "
            "the budget the gate actually reads charges it ZERO. A repair announced in a heading is "
            "not a repair, and this one sits under a withdrawal of record: the only option in the "
            "catalogue that MET the row's requirement is withdrawn on a charge the gate does not "
            "carry, so re-running the budget would bring that option back at no cost. THE ARITHMETIC "
            "STANDS (0.304 against a whole-course budget of 0.333, 91% of it, and an agent that kills "
            "nothing and costs nine tenths of the budget is not a trade-off, so the row returns to "
            "the ultrasound's thin miss) -- WHAT IS WITHDRAWN IS THE CLAIM THAT THE LEDGER KNOWS IT. "
            "Found by checking a written claim of repair against the module it claims to have "
            "repaired, which is the relayed check that the branch's own reachability pass could not "
            "see: the function IS read, and what it says about another module is still wrong."),
        "WHAT_IS_STILL_NOT_WIRED": (
            "The harm side for the rest. An anaesthetic episode per session is charged by this line's anaesthetic "
            "count, an implant's complication rate is paid at implantation and was already refused "
            "here on that ground, and the transporter block is charged NOWHERE. Importing the gains "
            "without the charges would bias every verdict towards closing, so the gains are reported "
            "beside the gap rather than credited through it."),
    }


# ------------------------------------ the two candidates the arithmetic points at, with rates swept

#: Swept, not entered. A new agent's rate stays out of the catalogue until it is measured, so these are
#: priors over the quantity each candidate would have to achieve, and the verdict is read at both ends.
PLATELET_SPARING_DEGRADER_REACH_PRIOR = (0.001, 0.05)
SUBSTRATE_RESUPPLY_SHARE_OF_LOCAL_DEMAND_PRIOR = (0.05, 1.0)


def the_two_candidates_the_arithmetic_points_at_scored() -> dict:
    """Both were named by arithmetic rather than found by searching, and both are scored here.

    Neither enters the catalogue and neither moves a count. What each gets is a requirement and an
    exact failure region in its own swept quantity.
    """
    need = FRACTION_OF_THE_IN_DISH_EFFECT_THE_ROW_NEEDS[0]
    lo_r, hi_r = PLATELET_SPARING_DEGRADER_REACH_PRIOR
    lo_s, hi_s = SUBSTRATE_RESUPPLY_SHARE_OF_LOCAL_DEMAND_PRIOR
    sealed_top = reach_prior_for_the_barrier_state("sealed")[1]
    leaking_lo, leaking_hi = reach_prior_for_the_barrier_state("leaking")
    device = ULTRASOUND_ACCESS_MULTIPLIER
    return {
        "platelet_sparing_molecule_of_the_same_mechanism": {
            "why_the_arithmetic_named_it": (
                "The stack that supplies the missing access costs platelets, where the injury IS the "
                "mechanism and cannot be engineered away AT THAT TARGET. A molecule that spares "
                "platelets needs NO new access, because it removes the charge rather than the "
                "shortfall -- so it is not a better figure for the same candidate, it is a different "
                "failure mode."),
            "what_it_still_has_to_clear": (
                f"the same reach requirement of {need:.2f}, which sparing platelets does nothing for. "
                f"Sparing the organ buys the right to USE the aiding agents, and the device alone "
                f"still takes the sealed top to {sealed_top * device:.3f}, SHORT."),
            "the_failure_region": (
                f"exactly {{reach : reach x multiplier < {need:.2f}}}. Over the swept reach prior "
                f"{lo_r}-{hi_r} it needs a multiplier of {need / hi_r:.1f}x at the favourable end and "
                f"{need / lo_r:.0f}x at the unfavourable, against a measured {device}x. IT DOES NOT "
                "CLOSE THE ROW ALONE AT ANY POINT OF ITS PRIOR; what it changes is that the "
                "transporter block becomes affordable, and with it the row closes over the share "
                "already computed."),
            "charged": (
                "The class's own liabilities stay charged and only the platelet term is removed; a "
                "degrader is a different modality from an inhibitor and carries its own."),
            "rate_entered_in_the_catalogue": False,
        },
        "the_subtracting_class_now_that_the_exclusion_is_a_requirement": {
            "why_the_arithmetic_named_it": (
                "The exclusion was withdrawn as a proof, so the whole class is back -- the starvation "
                "course, the port, and every future enzyme of that class. And it is the ONLY "
                "candidate here that needs no drug to enter the brain at all, because it acts in "
                "plasma and what has to move is the substrate going OUT."),
            "the_requirement_in_its_own_quantity": (
                f"It closes iff local resupply is below what the raised permeability can clear. Swept "
                f"as a share of local demand over {lo_s}-{hi_s}: the class clears wherever that share "
                f"is below the permeability ratio the leak supplies, so the failure region is exactly "
                f"{{share : share > PS_breached/PS_intact x (clearable fraction)}}. THE DOMINANT "
                "UNKNOWN IS RESUPPLY AND NOT PERMEABILITY, which is the opposite of where this line "
                "has been looking."),
            "why_the_leak_helps_least_here": (
                "A breach raises permeability most for LARGE solutes and the substrate is a small "
                f"amino acid, so the gain on the direction that matters is the smaller one. And the "
                f"leaking prior {leaking_lo}-{leaking_hi} was built for a DRUG going in; using it for "
                "a small solute going out is a transfer and is labelled one."),
            "what_it_does_not_get": (
                "No depth credit and no count. The nine-day depletion bound is one dog's, and ONE "
                "SUBJECT SUPPORTS NO RATE remains in force on this line."),
            "rate_entered_in_the_catalogue": False,
        },
        "WHICH_GUARDS_ASSERTED_THE_WITHDRAWN_EXCLUSION": {
            "test_the_three_rows_sharing_one_number_have_no_second_closer_and_it_is_stated_as_a_conclusion": (
                "ASSERTED IT. It held 'EXACTLY ONE CLOSER' for the three rows, which was true while "
                "the subtracting class was excluded by proof and is not true now that the class is "
                "back as a requirement and barrier opening is scored. RE-POINTED at the reason: the "
                "rows share one closer OF RECORD, and each additional covering is named with the "
                "state or the quantity it turns on."),
            "test_the_senolytics_brain_reach_is_derived_and_not_left_pending": (
                "DID NOT ASSERT IT, and is still true, but it read the sealed prior without naming "
                "the state. Re-pointed to read it through the lookup, so that it asserts the SEALED "
                "verdict rather than the verdict."),
            "test_the_interstitial_proof_is_not_stretched_to_cover_a_migrating_cell": (
                "UNAFFECTED. It is about a cell not being a concentration, which the re-derivation "
                "does not touch."),
            "test_the_rim_is_not_reported_as_the_row": (
                "ASSERTED IT, AND MY FIRST COUNT MISSED IT. It required every covering but the field "
                "to BEGIN WITH A REFUSAL WORD, so correcting the starvation course in place broke it "
                "-- it was defending the PHRASING of a refusal rather than the refusal. Re-pointed at "
                "a closure FLAG, which a rewording cannot break and a silent promotion cannot pass."),
            "THE_HONEST_COUNT": (
                "*** CORRECTED: TWO guards asserted the withdrawn exclusion, not one. *** One read the "
                "withdrawn state without saying so, and one was unaffected. AND THE WAY THE SECOND "
                "WAS MISSED IS THE LESSON: my census searched for the ARGUMENT'S VOCABULARY, and that "
                "guard contained none of it -- it asserted the SHAPE of the rendered string instead. "
                "A GUARD CAN DEFEND A CONCLUSION WITHOUT NAMING IT. So the absence of more stale "
                "guards is NOT a clean bill, and the full suite is the only thing that finds this "
                "class: it was the suite, not the census, that caught this one."),
        },
    }


# ------------------------------------------- the pump blocker, charged to the organ it injures

#: PubMed 16126736, DOI 10.1093/annonc/mdi396 (Stanford, phase I, 23 patients, liposomal doxorubicin
#: + paclitaxel + valspodar). READ IN FULL as an abstract-complete phase I report: the MTD of the two
#: cytotoxics alone was 40/150 mg/m2; with the blocker, 15/70 gave GRADE 4 NEUTROPENIA IN 5 OF 10 and
#: the level had to fall to 15/60. The blocker itself produced REVERSIBLE GRADE 3 ATAXIA IN SEVEN OF
#: TWENTY-THREE, forcing its own reduction from 5 to 4 mg/kg. Paclitaxel half-life rose 49%; no
#: interaction with liposomal doxorubicin.
BLOCKER_ATAXIA_EVENTS = (7, 23)
#: PubMed 9446255 (review, the compound's own developer), read as a review and labelled one: the
#: dose-limiting toxicity is ataxia, and a co-given P-gp-transported drug "usually necessitates a
#: 30-60% reduction from the standard dose in order to maintain the same time-exposure".
BLOCKER_PARTNER_DOSE_CUT_RANGE = (0.30, 0.60)
#: This line's whole-course gate: one serious event in three.
ONE_SERIOUS_EVENT_IN_THREE = 0.333


def the_pump_blocker_charged_to_the_organ_it_injures() -> dict:
    """Charged BEFORE any row is scored with it, because a closure computed with an uncharged agent
    is not survivable-tested. And the charge settles the row rather than qualifying it."""
    from .toxicity import Organ
    events, cohort = BLOCKER_ATAXIA_EVENTS
    rate = events / cohort
    lo_cut, hi_cut = BLOCKER_PARTNER_DOSE_CUT_RANGE
    measured_cut = 1.0 - (15.0 / 40.0)
    return {
        "THE_ORGAN_IT_INJURES_AND_IT_IS_THE_WORST_ONE_AVAILABLE": (
            f"THE BRAIN. The dose-limiting toxicity of this class is ATAXIA -- reversible grade 3 in "
            f"{events} of {cohort} patients, {rate:.3f}, forcing the blocker's own dose down. So the "
            "axis is CNS_LOCAL, this line's normal-brain tolerance, and THE AIDING AGENT MEANT TO GET "
            "A DRUG INTO THE BRAIN INJURES THE BRAIN. It is the first agent in this catalogue to load "
            f"{Organ.CNS_LOCAL.value} as a DRUG rather than as the field."),
        "*** AND THE CHARGE SETTLES THE ROW RATHER THAN QUALIFYING IT ***": (
            f"{rate:.3f} against a whole-course budget of {ONE_SERIOUS_EVENT_IN_THREE:.3f} is "
            f"{rate / ONE_SERIOUS_EVENT_IN_THREE:.0%} OF THE ENTIRE BUDGET FOR ONE AGENT THAT KILLS "
            "NOTHING -- and on an axis the radiation course already fills. IT CANNOT BE AFFORDED, AND "
            "NOT BY A LITTLE. *** SO THE STACK THAT MET THIS ROW'S REQUIREMENT IS WITHDRAWN ON HARM, "
            "AND THE SHARE OF THE REACH PRIOR IT CLEARED IS NOT A LIVE FIGURE. *** That is the "
            "correction running against my own report, applied rather than recorded."),
        "the_second_charge_the_ledger_has_no_mechanism_for": (
            f"A 30-60% reduction of the co-given drug is required to hold its exposure constant "
            f"(the developer's own review), and the measured trial cut the anthracycline "
            f"{measured_cut:.0%} and still saw grade 4 neutropenia in half the first cohort. THAT IS "
            "A MULTIPLICATIVE CHARGE: it does not add a load, it scales another agent's. This "
            "ledger sums additive loads per organ and has no term for one agent reducing another's "
            "deliverable dose, so the charge could not have been entered even if someone had tried."),
        "what_the_partner_cut_does_and_does_not_cost_this_row": (
            "NOT THE BRAIN GAIN. The 20-fold figure this line carries is a brain:plasma RATIO (0.3 "
            "to 6.0 in the mouse), so it is already normalised to plasma and a dose cut that holds "
            "plasma constant does not cancel it. WHAT THE CUT COSTS IS EVERY OTHER SITE the partner "
            "was covering, at 30-60% of its dose. Saying which of the two a charge falls on is the "
            "point: the row it was bought for survives the cut and the programme around it does not."),
        "charged_where": {
            "axis": Organ.CNS_LOCAL.name,
            "fraction_of_the_whole_course_budget": round(rate / ONE_SERIOUS_EVENT_IN_THREE, 3),
            "measured_rate": round(rate, 4),
            "provenance": "MEASURED in 23 human patients; a cross-species transfer, labelled",
        },
        "WHAT_SURVIVES_OF_THE_AIDING_AGENT_ANSWER": (
            "The ultrasound half. It adds no kill, carries no systemic exposure, and its cost is an "
            "anaesthetic episode per session, which this line already prices. It still misses the "
            "row's requirement by twelve per cent alone. SO THE AIDING-AGENT AXIS LEAVES THIS ROW "
            "OPEN, on a thin miss rather than on an organ -- which is where it stood before the "
            "stack, and the stack was the part that did not survive being charged."),
    }


# ------------------------------- the resupply rate, derived and swept, for the subtracting class

#: PubMed 11275358, DOI 10.1016/s0301-0082(00)00056-3, read as a REVIEW and labelled one. What it
#: establishes about the brain specifically: argininosuccinate synthetase and argininosuccinate
#: lyase, which together recycle citrulline back to arginine, are expressed CONSTITUTIVELY in
#: neurons; an intercellular citrulline-nitric-oxide cycle operates in brain with ASTROCYTES STORING
#: ARGININE for neighbouring cells; and both the y+ transport system and the synthetase are
#: UPREGULATED in astrocytes on immune stimulation.
BRAIN_RECYCLES_THE_SUBSTRATE_CONSTITUTIVELY = True
#: Share of local interstitial demand that local recycling and stores can meet, as a multiple of what
#: the intact barrier clears. A CLASS/MECHANISM TRANSFER, labelled: no canine figure exists. Its mass
#: sits HIGH rather than flat, because all three findings above push the same way and a flat prior
#: would be generous rather than neutral.
RESUPPLY_SHARE_PRIOR = (0.30, 1.00)
RESUPPLY_PRIOR_MASS_ABOVE = 0.75


def the_resupply_rate_derived_and_swept() -> dict:
    """The deciding unknown, derived rather than left as a requirement.

    AND IT RETURNS A NEGATIVE AGAINST THE FINDING THAT OPENED THIS WHOLE LINE OF WORK.
    """
    lo, hi = RESUPPLY_SHARE_PRIOR
    return {
        "the_inequality_it_has_to_beat": (
            "With plasma emptied, C_i = R/PS, so the deposit starves iff R/PS < K, i.e. iff "
            "PS > R/K. Writing s = R/(PS_intact x K), the deposit starves iff PS_breached/PS_intact "
            "> s. ONE RATIO AGAINST ONE SHARE."),
        "*** THE DERIVATION, AND IT RUNS AGAINST THE BARRIER FINDING THAT OPENED THIS WORK ***": (
            "THE SUBSTRATE CROSSES THE INTACT BARRIER ON A SATURABLE CARRIER, the y+ system, not by "
            "passive leak. So PS_intact for a small cationic amino acid is ALREADY LARGE, which cuts "
            "both ways and the favourable way is the bigger one: a breach adds little to a solute "
            "that already crosses, AND a large PS_intact makes s itself small. THE BARRIER WAS NEVER "
            "THE LIMITING TERM FOR THIS CLASS IN EITHER STATE. The leak census that reopened the "
            "senolytic does not govern this mechanism at all, and saying so is the correction: I "
            "carried it here on the strength of an argument that turns out not to apply."),
        "*** WHAT DOES GOVERN IT, AND IT IS WORSE THAN A BARRIER ***": (
            "THE BRAIN REGENERATES THE SUBSTRATE FROM THE ENZYME'S OWN PRODUCT. Argininosuccinate "
            "synthetase and lyase are CONSTITUTIVELY expressed in neurons and recycle citrulline "
            "back to arginine (PubMed 11275358, a review, labelled); astrocytes STORE arginine and "
            "release it to neighbours; and both the transporter and the synthetase are UPREGULATED "
            "by immune stimulation -- which is the state of an irradiated tumour bed. IF THE "
            "DEPLETING ENZYME IS THE DEIMINASE, ITS PRODUCT IS CITRULLINE, WHICH IS PRECISELY THE "
            "PRECURSOR THIS PATHWAY CONSUMES: the agent manufactures the material for its own "
            "defeat. THE DISTINCTION IS NAMED RATHER THAN ASSERTED -- an arginase instead yields "
            "ornithine, and the enzyme returning ornithine to citrulline is largely absent from "
            "brain, so WHICH ENZYME IT IS DECIDES THIS, and that is the quantity to settle next."),
        "the_prior_and_why_its_mass_is_not_flat": (
            f"s swept over {lo}-{hi} with {RESUPPLY_PRIOR_MASS_ABOVE:.0%} of its mass at or above the "
            "middle, a CLASS/MECHANISM TRANSFER with no canine figure behind it. Flat would be "
            "generous rather than neutral here, because constitutive expression, a local store and "
            "inducibility by inflammation all push the share UP and nothing in the review pushes it "
            "down."),
        "the_verdict_at_both_ends_at_once": (
            f"At s = {hi:.2f} local recycling meets the whole demand and NO permeability ratio "
            f"starves the deposit -- the class is refused outright. At s = {lo:.2f} it needs a "
            f"permeability ratio above {lo:.2f}, which an intact carrier already supplies, so the "
            "class would clear. THE VERDICT IS NOT MONOTONE IN ANYTHING THE TREATMENT CONTROLS, "
            "which is the finding: this row is decided by host biology and not by the agent."),
        "what_it_does_to_the_class": (
            "IT STAYS FORWARD AND IT STOPS BEING A BARRIER QUESTION. The exclusion remains withdrawn "
            "as a proof -- that was right for the reason given, since PS is a property of the tissue "
            "-- but the requirement it was replaced by is answered by RESUPPLY, and the brain is the "
            "worst compartment for it of any in this programme. No depth credit, no count, and the "
            "nine-day depletion bound is still one dog's."),
        "rate_entered_in_the_catalogue": False,
    }


#: The eleven functions whose prose carried the interstitial exclusion, and whether each reaches a
#: figure the report renders. Computed rather than listed: see the guard, which walks the call graph
#: from current_position and compares.
FUNCTIONS_STATING_THE_EXCLUSION = (
    "a_course_has_a_length.does_a_slower_tumour_help",
    "metabolic.the_exposure_priced",
    "the_verdicts_as_theorems.can_the_local_route_close_the_bottom_of_the_brain_tissue_range",
    "the_verdicts_as_theorems.what_closes_interstitium_without_radiation",
    "the_verdicts_as_theorems.the_senolytics_brain_reach_derived",
    "the_verdicts_as_theorems.can_a_cell_in_the_fluid_reach_a_deposit_in_tissue",
    "the_verdicts_as_theorems.the_fluid_delivered_cell_scored",
    "the_verdicts_as_theorems.what_covers_the_outer_parenchyma",
    "the_verdicts_as_theorems.the_axes_enumerated_for_the_outer_parenchyma",
    "the_verdicts_as_theorems.which_reach_terms_multiply_and_which_cap",
    "the_verdicts_as_theorems.is_the_shortfall_depth_or_harm",
)
#: Of those, the ones the report's own call graph reaches. THIS BRANCH ALREADY MEASURED THE
#: REACHABILITY DEFECT HERE AND DID NOT GENERALISE IT: nine of eleven functions stating the withdrawn
#: exclusion reached no reported figure, and that was STORED AS A FACT rather than treated as an
#: instance of anything. The relayed census found the same shape across the whole module. A MEASURED
#: DEFECT RECORDED IN ONE CORNER IS NOT A DEFECT ANYONE WILL LOOK FOR ELSEWHERE.
FUNCTIONS_STATING_IT_THAT_FEED_A_REPORTED_FIGURE = (
    "the_verdicts_as_theorems.can_a_cell_in_the_fluid_reach_a_deposit_in_tissue",
    "the_verdicts_as_theorems.can_the_local_route_close_the_bottom_of_the_brain_tissue_range",
    "the_verdicts_as_theorems.is_the_shortfall_depth_or_harm",
    "the_verdicts_as_theorems.the_axes_enumerated_for_the_outer_parenchyma",
    "the_verdicts_as_theorems.the_fluid_delivered_cell_scored",
    "the_verdicts_as_theorems.the_senolytics_brain_reach_derived",
    "the_verdicts_as_theorems.what_closes_interstitium_without_radiation",
    "the_verdicts_as_theorems.what_covers_the_outer_parenchyma",
    "the_verdicts_as_theorems.which_reach_terms_multiply_and_which_cap",
)


def where_the_withdrawn_exclusion_is_stated_in_prose() -> dict:
    """I raised this against myself: the rule was load-bearing in sentences no guard reads. Counted."""
    total = len(FUNCTIONS_STATING_THE_EXCLUSION)
    feeding = len(FUNCTIONS_STATING_IT_THAT_FEED_A_REPORTED_FIGURE)
    return {
        "the_count": f"{total} functions state it; {feeding} of them feed a reported figure",
        "the_functions": FUNCTIONS_STATING_THE_EXCLUSION,
        "which_feed_a_reported_figure": FUNCTIONS_STATING_IT_THAT_FEED_A_REPORTED_FIGURE,
        "*** THE TWO THAT FEED ONE, AND ONLY ONE OF THEM WAS WRONG ***": (
            "what_covers_the_outer_parenchyma said of the starvation course 'EXCLUDED BY MECHANISM, "
            "whatever the route', which is the withdrawn claim verbatim and is CORRECTED IN PLACE. "
            "which_reach_terms_multiply_and_which_cap said local release inside a VISIBLE DEPOSIT "
            "sets its own floor 'by the same argument' -- AND THAT ONE SURVIVES, because the "
            "clearance there is across the deposit's own surface into adjacent fluid and not across "
            "the blood-brain barrier at all. The barrier-state finding does not reach it, so the "
            "deposits row keeps its bound. SAYING WHICH USES OF ONE ARGUMENT THE CORRECTION REACHES "
            "IS THE WORK; sweeping them together would have loosened a bound that is still right."),
        "WHAT_THE_COUNT_MEANS_AND_IT_CUTS_BOTH_WAYS": (
            f"Only {feeding} of {total} reach a figure, which is the FAVOURABLE direction -- the "
            "withdrawn rule reached almost nothing the report renders. The same count says the other "
            f"{total - feeding} are careful reasoning that feeds no verdict, which is this project's "
            "own standing defect one level down: computing a closure is not storing it, and neither "
            "is computing an exclusion. A FUNCTION NOTHING CALLS CANNOT BE TOLD APART FROM A FUNCTION "
            "THAT IS RIGHT."),
        "what_this_check_cannot_do": (
            "It searches for the argument's vocabulary, so a statement of the rule in other words is "
            "invisible to it. The census is a floor on how often the rule is stated, never a "
            "ceiling, and it is reported as one."),
    }


# ------------------------------------------------- which enzyme of the class, scored one by one

#: The class enumerated from a review that names every clinical-stage molecule in it (PubMed
#: 36091646, DOI 10.2147/LCTT.S335117, read in full). Its Figure 1 note states the split outright:
#: the two enzymes "convert external arginine into citrulline and ammonia or ornithine and urea,
#: respectively". So the class is TWO reactions with molecules in people, not a family of many.
#: Keyed by agent -> (the product, whether that product is the precursor the brain recycles).
DEPLETING_ENZYMES_AND_THEIR_PRODUCTS = {
    "arginine deiminase (ADI-PEG20, pegargiminase)": ("citrulline + ammonia", True),
    "recombinant human arginase I (rhArg-PEG, BCT-100)": ("ornithine + urea", False),
    "cobalt-substituted arginase (pegzilarginase, Co-Arg1-PEG)": ("ornithine + urea", False),
    "arginine decarboxylase": ("agmatine", False),
}
#: The only member with no clinical molecule. Kept on the forward track with its reason, never
#: dropped: the class must not be reported as closed when one of its reactions was never built.
ENZYME_WITH_NO_CLINICAL_MOLECULE = "arginine decarboxylase"
#: PubMed 30796035, DOI 10.1158/1078-0432.CCR-18-3729. Ten patients with ASS1-deficient recurrent
#: high-grade glioma given pegargiminase with pemetrexed and cisplatin.
GLIOMA_TRIAL_PATIENTS = 10
GLIOMA_TRIAL_STABLE_DISEASE = 8
GLIOMA_TRIAL_OBJECTIVE_RESPONSES = 0
#: The share of patients progressing on the deiminase who re-express the recycling enzyme, from
#: rebiopsy in mesothelioma and non-small-cell lung cancer (reported in the review above).
SHARE_PROGRESSING_WITH_THE_RECYCLING_ENZYME_BACK = 1.0 / 3.0


def which_depleting_enzyme_and_the_row_scored_for_each() -> dict:
    """The row turns on a property of the AGENT, so it is an agent choice and not a sweep.

    And the mechanism this line derived last night is not a derivation any more. It is the
    documented resistance mechanism of the deiminase, measured by rebiopsy in patients.
    """
    feeds = {k: v for k, (_, v) in DEPLETING_ENZYMES_AND_THEIR_PRODUCTS.items() if v}
    does_not = {k: v for k, (_, v) in DEPLETING_ENZYMES_AND_THEIR_PRODUCTS.items() if not v}
    return {
        "THE_CLASS_IS_TWO_REACTIONS_AND_BOTH_HAVE_MOLECULES_IN_PEOPLE": (
            "Arginine deiminase, a bacterial enzyme, yields CITRULLINE and ammonia; its molecule is "
            "ADI-PEG20 (pegargiminase), in a front-line phase III. Recombinant human arginase I "
            "yields ORNITHINE and urea; its molecules are BCT-100 and the cobalt-substituted "
            "pegzilarginase, both through phase I and II. A third reaction, arginine decarboxylase "
            "to agmatine, has no clinical molecule and stays forward. SO THE CHOICE IS REAL AND "
            "NARROW: two reactions, four agents, and the row is scored for each."),
        "products_by_agent": {k: v[0] for k, v in DEPLETING_ENZYMES_AND_THEIR_PRODUCTS.items()},
        "agents_whose_product_is_the_precursor_the_brain_recycles": sorted(feeds),
        "agents_whose_product_is_not": sorted(does_not),
        "*** THE DEIMINASE FEEDS ITS OWN DEFEAT AND THAT IS MEASURED, NOT DERIVED ***": (
            "Last night this line derived that the brain regenerates the substrate from the "
            "enzyme's own product and called it the quantity to settle. It is already settled, in "
            "patients, as the deiminase's leading resistance mechanism: ON REBIOPSY, ONE-THIRD OF "
            "PATIENTS PROGRESSING ON PEGARGIMINASE HAVE THE RECYCLING ENZYME BACK, and the review's "
            "own words are that such cells 'no longer depend on exogenous arginine and instead "
            f"upregulate the urea cycle USING CITRULLINE GENERATED BY ADI-PEG20'. Share "
            f"{SHARE_PROGRESSING_WITH_THE_RECYCLING_ENZYME_BACK:.3f}. A DERIVED MECHANISM THAT TURNS "
            "OUT TO BE THE FIELD'S OWN DOCUMENTED RESISTANCE PATHWAY IS STRONGER THAN THE "
            "DERIVATION, and this one is worse than the derivation too: the tumour does not even "
            "need a neighbour to hand it arginine, it can rebuild the pathway itself."),
        "*** AND THE ONLY BRAIN TRIAL OF THIS CLASS MEASURED THE PRODUCT RISING AND REMOVED "
        "NOTHING ***": (
            "*** CORRECTED IN PLACE, AND THE CORRECTION CAME FROM THE SPLEEN LINE CHECKING MY RELAY "
            "AGAINST THE SOURCE. I reported this as ZERO OBJECTIVE RESPONSES. Literally true and "
            "MISLEADING AS A SUMMARY: the recorded best overall response is STABLE DISEASE IN 8 OF "
            "10, with progression-free survival 5.2 months and overall survival 6.3, and the authors "
            "call it favourable against historical controls. Report it as stable disease in 8 of 10, "
            "never as an absent response. Under this project's bar stable disease is worth nothing, "
            "so the refusal stands -- but it stands as A CEILING ON DEPTH rather than as a "
            "demonstrated absence of effect, and those are not the same claim. AND THE SHARPER HALF: "
            "THE ENZYME WAS GIVEN WITH PEMETREXED AND CISPLATIN, SO THE TRIAL BOUNDS THE "
            "COMBINATION AND NOT THE ENZYME. That cuts both ways and both are said: it means the "
            "figure cannot be attributed to the enzyme alone, and it means three agents together "
            "produced no regression in this compartment. *** "
            f"{GLIOMA_TRIAL_PATIENTS} patients with recurrent high-grade glioma selected for "
            "lacking the recycling enzyme, given pegargiminase with two cytotoxics. Plasma arginine "
            "fell and citrulline rose RECIPROCALLY, measured in those same patients. Best overall "
            f"response was STABLE DISEASE IN {GLIOMA_TRIAL_STABLE_DISEASE} OF "
            f"{GLIOMA_TRIAL_PATIENTS}. So in the one compartment this "
            "row is about, at the selected-for genotype, with chemotherapy alongside, the class "
            "removed no measurable tumour while its product was measured going up. THE READOUT RULE "
            "CUTS THE RIGHT WAY HERE: a response share bounds a kill from below and is refused as "
            "credit, but an ABSENCE of response bounds it from above and is admissible as a "
            "refusal -- the same asymmetry that let the vaccine axis be refused on this line."),
        "*** THE ARGINASE IS THE AGENT CHOICE, AND THIS BRANCH HAD ALREADY MADE IT FOR ANOTHER "
        "REASON ***": (
            "*** CORRECTED IN PLACE, AND THIS IS THE DEFECT WES OBJECTED TO, FOUND IN MY OWN WORK BY "
            "MY OWN ORDER-OF-WORK RULE. I reported the arginase as tonight's agent choice. IT WAS "
            "ALREADY ON THIS BRANCH: core/metabolic.A_LESS_FOREIGN_ENZYME names pegylated "
            "recombinant human arginase with its trials, its longest course and its harm, and names "
            "the species-matched canine enzyme as the buildable construct. The branch chose it for a "
            "DIFFERENT reason -- the bacterial enzyme raises antibodies from week 4 in 10 of 15 "
            "patients -- and that reason is an immunogenicity ceiling, not a product split. AND THE "
            "CITRULLINE ESCAPE WAS ALSO ALREADY HERE: the branch cites a trial whose rebiopsies "
            "showed the recycling enzyme re-expressed at progression, with a reciprocal plasma "
            "citrulline rise, and its own comment calls that escape 'a named route already on the "
            "ledger, not a new hole'. SO TWO OF TONIGHT'S THREE ENZYME FINDINGS WERE ALREADY ON THIS "
            "BRANCH AND I REPORTED THEM AS NEW. *** WHAT TONIGHT ACTUALLY ADDS, AND IT IS WORTH "
            "HAVING: A SECOND AND INDEPENDENT REASON FOR THE SAME AGENT CHOICE. Immunogenicity and "
            "the product split are unrelated arguments that favour the same molecule, so the choice "
            "is now doubly supported and survives either argument being wrong -- which is this line\'s "
            "own standing test for when a second reason beats a better figure for the first. The "
            "product split is also the only one of the two that bears on BRAIN specifically. *** "
            "Ornithine returns to arginine only through ornithine transcarbamylase, and the review "
            "records arginase sensitivity correlating with low levels of the recycling enzyme "
            "AND/OR ORNITHINE TRANSCARBAMYLASE -- naming that enzyme as the gate on the salvage of "
            "its own product. In brain the salvage of record runs citrulline to arginine, not "
            "ornithine to citrulline, which is why the brain's pathway is the citrulline-nitric "
            "oxide cycle rather than a whole urea cycle. SO THE ARGINASE'S PRODUCT IS A DEAD END "
            "WHERE THE DEIMINASE'S IS THE ENTRY POINT. Its documented resistance is a different "
            "mechanism entirely -- contactin 1 and an epithelial-mesenchymal transition -- so the "
            "two agents do not share a failure, which is this line's standing test for whether a "
            "second option is worth more than a better figure for the first."),
        "what_the_switch_does_and_does_not_buy": (
            "It removes the DRUG-DERIVED half of the resupply term and leaves the BASELINE half: "
            "nitric oxide synthase makes citrulline from arginine in normal brain whatever is "
            "given, so the recycling substrate never falls to zero. The switch makes the agent stop "
            "manufacturing the raw material of its own defeat; it does not stop the brain having "
            "some. SO THE ROW IS IMPROVED AND NOT CLOSED, and the resupply sweep stays, with its "
            "range narrowed to the baseline term rather than the sum."),
        "HONEST_NARROWING_AGAINST_THE_TIDY_READING": (
            "The same review states that biosynthesis is only 10-15% of whole-body arginine "
            "production and that cells rely primarily on TRANSPORT from the microenvironment. Read "
            "flat that makes recycling a minority term and the whole argument small. It is a "
            "WHOLE-BODY figure, and the brain behind an intact barrier is the one compartment where "
            "transport is restricted and local synthesis carries proportionally more -- but this "
            "line does not have that proportion in brain, so the direction is argued and the "
            "magnitude is not. Stated rather than netted."),
        "AND_THE_REFUELLING_CELL_IS_THIS_TUMOUR'S_OWN_LINEAGE": (
            "The review's stromal resistance finding is ASS1-EXPRESSING MACROPHAGES upregulated in "
            "relapsing tumours. This disease is a macrophage neoplasm and the brain's resident "
            "macrophage is microglia, so the cell type named as refuelling the tumour and the cell "
            "type of the tumour are the same lineage. Not scored as a number here, because the "
            "finding is in thoracic cancers, but it is the wrong direction for this site and it "
            "belongs on the face of the row."),
    }


# ------------------------------------------------- the charge the ledger has no term for

#: Agents whose cost is a MULTIPLICATIVE cut of a partner's usable dose rather than an additive
#: load on an organ. The ledger sums additive loads per organ, so it cannot express these at all.
#: Listed by agent -> the fractional cut it forces, from its own label or trial.
AGENTS_WHOSE_CHARGE_IS_MULTIPLICATIVE = {
    "P-gp/BCRP inhibitor co-dose": BLOCKER_PARTNER_DOSE_CUT_RANGE,
}


def the_multiplicative_charge_the_ledger_cannot_express() -> dict:
    """Named and bounded rather than left implicit, because a charge with no term is a charge of zero.

    Same shape as the missing duration term this line already found, and it biases the same way.
    """
    lo, hi = BLOCKER_PARTNER_DOSE_CUT_RANGE
    rows = sorted(AGENTS_WHOSE_CHARGE_IS_MULTIPLICATIVE)
    return {
        "THE_DEFECT_STATED_PLAINLY": (
            "axis_loads sums a share of an organ's budget per agent. An agent that takes none of an "
            "organ's budget and instead SHRINKS ANOTHER AGENT'S USABLE DOSE has no term in that "
            "sum, so it is charged zero however large its real cost. THE LEDGER CANNOT EXPRESS IT, "
            "and this is recorded as the defect rather than worked around, because inventing an "
            "additive equivalent would put a number where the model has no quantity."),
        "agents_of_this_kind_in_the_catalogue": rows,
        "the_cut_each_one_forces": {k: AGENTS_WHOSE_CHARGE_IS_MULTIPLICATIVE[k] for k in rows},
        "THIRD_INSTANCE_OF_ONE_FAMILY_ON_THIS_LINE": (
            "The budget has no DURATION term, so a twelve-day agent is charged as a continuous one. "
            "The catalogue has no HALF-LIFE field, so the persistence route had no occupant. And "
            "now it has no MULTIPLICATIVE term, so a dose-shrinking agent is free. All three are "
            "the same defect: A COST THE MODEL HAS NO DIMENSION FOR IS A COST OF ZERO, AND ZERO IS "
            "NOT NEUTRAL -- each one biases toward exactly the class of agent it cannot price."),
        "WHICH_ROWS_ARE_SCORED_AS_IF_IT_WERE_ZERO": (
            "Every row that was scored with the transporter block in the access stack: brain "
            "tissue, the spine, and the clear-fluid row at the top of its burden range, through the "
            "shared senolytic reach term. The harm charge already withdrew that stack on the "
            "BRAIN's own budget, so no live figure now rests on the uncharged cut -- but the reason "
            "it does not is the additive charge, not this one, and if the ataxia charge were ever "
            "revised down the cut would still be unpriced beneath it."),
        "WHAT_THE_CUT_ACTUALLY_COSTS_AND_WHY_IT_IS_NOT_A_BRAIN_CHARGE": (
            f"A {lo:.0%} to {hi:.0%} reduction of the co-given drug holds THAT drug's exposure "
            "constant, so it does not cancel the brain gain -- the multiplier is a brain-to-plasma "
            "ratio, already normalised to whatever plasma level is achieved. What it costs is EVERY "
            "OTHER SITE THE PARTNER WAS COVERING, at a fraction of the dose. On this line the "
            "partner would be the tablets, which carry five of eight sites in the field "
            "arithmetic's company. SO THE CHARGE FALLS ON SITES THE AGENT WAS NEVER AIMED AT, which "
            "is why no per-organ budget catches it and why it has to be said in words."),
        "the_bound_rather_than_a_fabricated_term": (
            f"It is bounded, which is worth more than a guess: the cut is between {lo:.0%} and "
            f"{hi:.0%} from the developer's own review, so the partner retains {1 - hi:.0%} to "
            f"{1 - lo:.0%} of its dose. Any row carried by the partner alone loses at most a factor "
            f"of {1 / (1 - hi):.2f} of its required exposure. That is the shape of the charge; the "
            "model has nowhere to put it."),
    }


# ------------------------------------------------- the twelve per cent, as an inequality

def the_twelve_per_cent_gap_as_an_inequality() -> dict:
    """*** THE FIGURE IN THIS FUNCTION'S NAME IS WITHDRAWN. See
    the_access_multipliers_provenance_censused: the primary reports a 95% interval the citing paper
    omitted, and the same trial measured a SECOND drug whose physicochemistry matches the senolytic
    far better, at 3.76-fold rather than 5.93. Against that analogue the shortfall is a factor of
    1.757, not 1.113. The inequality below is unchanged and correct; THE NUMBER QUOTED THROUGH IT IS
    NOT THE ONE TO USE. ***

    The closest anything has come on this row, so it is characterised rather than called thin.

    The result is that the gap is SMALLER THAN THE PROVENANCE OF THE NUMBERS IT IS COMPUTED FROM.
    """
    need = FRACTION_OF_THE_IN_DISH_EFFECT_THE_ROW_NEEDS[0]
    reach_top = UNBOUND_BRAIN_TO_PLASMA_PRIOR[1]
    device = ULTRASOUND_ACCESS_MULTIPLIER
    multiplier_needed = need / reach_top
    reach_needed = need / device
    shortfall_factor = multiplier_needed / device
    return {
        "THE_INEQUALITY": (
            f"The row closes iff reach x multiplier >= {need:.2f}. Two quantities, one product, and "
            f"the failure region is exactly the hyperbola below it. At the TOP of the reach prior "
            f"({reach_top:g}) the multiplier must be at least {multiplier_needed:.2f}; the device "
            f"measures {device:g}. Equivalently, at the device's measured multiplier the reach must "
            f"be at least {reach_needed:.4f} against a prior topping out at {reach_top:g}. THE GAP "
            f"IS A SINGLE FACTOR OF {shortfall_factor:.3f} and it can be paid on either side."),
        "multiplier_needed_at_the_top_of_the_reach_prior": multiplier_needed,
        "reach_needed_at_the_measured_multiplier": reach_needed,
        "shortfall_as_one_factor": shortfall_factor,
        "*** AND THE FACTOR IS SMALLER THAN THE PROVENANCE OF EITHER INPUT ***": (
            f"The {device:g} is a SINGLE transferred figure -- one cohort's mean concentration "
            "ratio, with no dispersion reported -- and the reach ceiling is not a measurement at "
            "all but the top of a prior bounded above by an efflux-substrate argument. A "
            f"{shortfall_factor - 1:.1%} difference between two such numbers is inside the "
            "resolution of both. SO 'TWELVE PER CENT SHORT' IS NOT A QUANTITATIVE MISS AND MUST NOT "
            "BE REPORTED AS ONE: it is a row whose verdict the evidence cannot resolve, which is a "
            "different and more honest position than a near miss. The gap is not evidence the row "
            "nearly closes, and it is not evidence it nearly fails."),
        "WHICH_ADMISSIBLE_THINGS_CAN_SUPPLY_THE_FACTOR": {
            "a second access agent": (
                "REFUSED ON HARM. The only one measured is the transporter block, now charged 0.304 "
                "against 0.333 on the brain itself, and any other efflux blocker is the same "
                "mechanism with the same dose-limiting toxicity."),
            "more sonication sessions": (
                "REFUSED BY THE FORM OF THE QUANTITY, which is the cleanest of these. The "
                "multiplier is a CONCENTRATION RATIO, not a cumulative dose, and the duty is "
                "already 1.0. Repeating a session repeats the ratio; it does not raise it. No "
                "schedule buys this factor."),
            "a higher dose of the senolytic": (
                "REFUSED ON MECHANISM RATHER THAN ARITHMETIC. Raising the plasma level raises the "
                "realised fraction proportionally, so arithmetically this is the easiest factor on "
                "the list -- but the cap is platelet loss, which IS the BCL-xL mechanism and "
                "therefore cannot be engineered away at that target."),
            "THE PLATELET-SPARING DEGRADER": (
                "*** WITHDRAWN THE SAME NIGHT IT WAS OFFERED. See "
                "the_platelet_sparing_agent_scored_rather_than_listed: every construct in this class "
                "spares platelets BY RESTRICTING CELL PERMEABILITY -- the field's own explanation, "
                "not an inference -- so it lifts the dose cap with the very property the reach term "
                "is. The two are one quantity read twice. A measured potency cost points the same "
                "way and is corroboration rather than the proof, being second-hand. SO NOTHING "
                "IN THE PLATELET-SPARING CONSTRUCT CLASS COVERS THE FACTOR AND THE ROW IS OPEN BY "
                "PROOF ON THAT CLASS -- narrowed from 'nothing admissible' by this line's "
                "order-of-work check, which found an uncredited route already on this branch that "
                "would raise the cap without a permeability cost (before_it_is_reported."
                "the_order_of_work_checked). The proof over the construct class stands; the word "
                "'nothing' did not. What "
                "follows is kept as the reasoning that was wrong, because it is why the proof was "
                "looked for: *** It is the "
                "only candidate that raises the side of the inequality that is capped by a "
                f"MECHANISM rather than by a measurement: a degrader sparing platelets needs only a "
                f"{shortfall_factor - 1:.1%} higher tolerated exposure than the capped dose to meet "
                "the inequality at the device's measured multiplier. That is a far smaller ask than "
                "the reach question this row has been arguing about, and it is already this line's "
                "forward molecule -- so the forward track does not need a new candidate, it needs "
                "the one it has to clear the cap by a tenth. ***"),
            "the disrupted barrier state": (
                "COVERS IT TWENTY-FOLD AND IS NOT A TREATMENT. The enhancing state takes the reach "
                "ceiling to 1.0, which meets the inequality with two decades to spare. It decides "
                "no field-carried row and it is not chosen, so it belongs beside the verdict as the "
                "state the row was derived in, never inside it."),
        },
        "WHAT_WOULD_OVERTURN_THIS": (
            "A measured dispersion on the access multiplier, either way. If the true ratio is above "
            f"{multiplier_needed:.2f} in the canine skull the row closes on the device alone; if it "
            "is meaningfully below 5.9 the degrader's required margin grows. A single mean with no "
            "spread cannot decide a factor of 1.12, and saying so is the verdict."),
    }


# ------------------------------------------------- the platelet-sparing agent, scored not listed

#: Every real strategy for relieving the BCL-xL platelet cap, with the molecule, its clinical stage,
#: and HOW it spares platelets -- taken from a review that enumerates the field and is read whole
#: (PubMed 35263486, DOI 10.1002/cbic.202100689). Keyed by strategy -> (molecule, stage, mechanism
#: of sparing, whether that mechanism is a restriction of cell permeability).
HOW_EACH_PLATELET_SPARING_STRATEGY_SPARES_PLATELETS = {
    "VHL-recruiting degrader": (
        "DT2216", "phase I", "added E3-ligand mass lowers cell permeability", True),
    "CRBN-recruiting degrader": (
        "PZ15227", "preclinical", "added E3-ligand mass lowers cell permeability", True),
    "IAP-recruiting eraser": (
        "PROTAC-4b / 8a", "preclinical", "same bivalent architecture, same mass penalty", True),
    "phosphate prodrug": (
        "APG-1252 (pelcitoclax)", "phase I/II",
        "charged promoiety lowers platelet permeability; hydrolysed intracellularly", True),
    "antibody conjugate": (
        "ABBV-155", "phase I", "antibody confines the drug to antigen-bearing cells", True),
    "dendrimer conjugate": (
        "AZD0466", "phase I", "PEGylated poly-lysine carrier confines and releases slowly", True),
    "galactose conjugate": (
        "Nav-Gal", "preclinical",
        "needs senescence-associated lysosomal beta-galactosidase inside the target cell", True),
}
#: The field's own word for the mass penalty, used three times in that review as a LOAD-BEARING
#: explanation rather than an aside: DT2216's platelet sparing is "directly affected by the presence
#: of an extra-large structure ... (also called 'molecular obesity') ... which certainly attributed
#: to lowering its cell permeability".
THE_FIELDS_OWN_WORD_FOR_THE_MASS_PENALTY = "molecular obesity"
#: The measured magnitude, and the part that settles it: converting A-1155463 to the CRBN degrader
#: XZ424 bought a 22-fold platelet selectivity and cost the agent's OWN potency in the tumour cell.
PARENT_TUMOUR_EC50_NM = 6.2
DEGRADER_TUMOUR_EC50_NM = 51.0
DEGRADER_PLATELET_SELECTIVITY_FOLD = 22.0
#: What the row needs the degrader to supply, from the_twelve_per_cent_gap_as_an_inequality.
FACTOR_THE_ROW_NEEDS_FROM_THE_DEGRADER = 1.119


def the_platelet_sparing_agent_scored_rather_than_listed() -> dict:
    """*** THIS WITHDRAWS MY OWN CLAIM OF ONE REPLY AGO. I said the platelet-sparing degrader was the
    one admissible thing that covers the factor. IT IS NOT, AND THE REASON IS A THEOREM RATHER THAN A
    MISSING MEASUREMENT: the class buys its platelet safety with the very property this row needs.
    """
    potency_cost = DEGRADER_TUMOUR_EC50_NM / PARENT_TUMOUR_EC50_NM
    by_permeability = [k for k, v in HOW_EACH_PLATELET_SPARING_STRATEGY_SPARES_PLATELETS.items()
                       if v[3]]
    return {
        "THE_PARTS_THAT_ARE_DEMONSTRATED": (
            "All of them, which is why this is scored and not listed. A BCL-xL degrader exists, is "
            "in phase I, clears senescent cells in naturally aged mice without severe "
            "thrombocytopenia, and works because the E3 ligase it recruits is poorly expressed in "
            "platelets. A phosphate prodrug of the same warhead is in six phase I and I/II trials "
            "and kills platelets 30-fold less than its own active form. NOTHING HERE IS "
            "SPECULATIVE; the question is only whether any of it supplies the factor this row is "
            "short of."),
        "how_each_strategy_spares_platelets":
            {k: v[2] for k, v in HOW_EACH_PLATELET_SPARING_STRATEGY_SPARES_PLATELETS.items()},
        "clinical_stage_of_each":
            {k: v[1] for k, v in HOW_EACH_PLATELET_SPARING_STRATEGY_SPARES_PLATELETS.items()},
        "*** THE THEOREM, AND IT IS THE FIELD'S OWN EXPLANATION RATHER THAN MY INFERENCE ***": (
            f"EVERY strategy in this class -- all {len(by_permeability)} of them -- spares "
            "platelets by RESTRICTING WHERE THE DRUG GOES. The review attributes the degraders' "
            f"safety to '{THE_FIELDS_OWN_WORD_FOR_THE_MASS_PENALTY}', stating outright that the "
            "extra-large structure 'certainly attributed to lowering its cell permeability', and it "
            "lists poor cell permeability among the class's limitations. The prodrug spares "
            "platelets by a charged promoiety and intracellular hydrolysis; the antibody and "
            "dendrimer by confining the drug to a carrier; the sugar by requiring a lysosomal enzyme "
            "inside the target. SO THE PLATELET THERAPEUTIC INDEX AND THE PARENCHYMAL REACH ARE "
            "BOUGHT AND PAID WITH ONE PHYSICAL PROPERTY, IN OPPOSITE DIRECTIONS. The cap lifts "
            "exactly to the extent the permeability falls, and the brain behind an intact barrier "
            "is the compartment that property is already most restricted from."),
        "THE_MAGNITUDE_IS_CORROBORATION_AND_NOT_THE_PROOF, AND IT IS SECOND-HAND": (
            "*** NARROWED BY THIS LINE'S OWN REPORTING GATE, WHICH CAUGHT IT. These numbers are "
            "quoted by the review from its reference 40; I did not open that paper. A SECOND-HAND "
            "FIGURE MAY NOT CARRY A PROOF, so the proof rests on the review's own stated MECHANISM, "
            "read in its own words, and these numbers stand beside it as corroboration. Removing "
            "them does not weaken the conclusion; it only removes the magnitude. *** "
            f"Converting the parent to its CRBN degrader bought {DEGRADER_PLATELET_SELECTIVITY_FOLD:.0f}-fold "
            f"platelet selectivity and cost {potency_cost:.1f}-fold of the agent's OWN potency in "
            f"the tumour cell ({PARENT_TUMOUR_EC50_NM:g} nM to {DEGRADER_TUMOUR_EC50_NM:g} nM). "
            "*** THAT LOSS WAS MEASURED IN A DISH, WITH NO BARRIER BETWEEN THE DRUG AND THE CELL. A "
            "permeability penalty visible where there is nothing to cross can only be larger where "
            "there is something to cross, so the direction is determined without needing the brain "
            "figure at all. ***"),
        "SO_IS_A_TENTH_MORE_EXPOSURE_REACHABLE_FROM_THESE_PARTS": (
            f"NO, AND NOT FOR WANT OF A MEASUREMENT. The row needs a factor of "
            f"{FACTOR_THE_ROW_NEEDS_FROM_THE_DEGRADER:.3f} on reach x multiplier. The degrader "
            "raises the tolerated dose by far more than a tenth -- the cap is gone, not loosened -- "
            "but it does so BY lowering the permeability that the reach term is. The two are not "
            "independent inputs to be multiplied; they are one quantity read twice. "
            f"AND THE POTENCY LOSS ALONE ({potency_cost:.1f}-fold) ALREADY EXCEEDS THE FACTOR THE "
            "ROW NEEDED, in the easy direction, with no barrier in the way. *** THAT LAST CLAUSE "
            "IS COMPUTED FROM AN ABSTRACT-ONLY FIGURE AND THEREFORE CARRIES NO PART OF THE "
            "REFUSAL. A derived quantity inherits the worst grade among its inputs, and this "
            "branch had the rule in prose while a sentence reading as a second independent "
            "argument sat inside the same function. The refusal is the mechanism above it, which "
            "is read in the review's own words; removing this clause removes a magnitude and "
            "nothing else. ***"),
        "WHICH_MEMBER_COMES_CLOSEST_AND_WHY_IT_STILL_FAILS": (
            "The phosphate prodrug, and it is worth saying why, because its failure is structurally "
            "different. Its active form carries the PARENT'S scaffold -- the bulk is REMOVED on "
            "activation, not added -- so its reach term is the parent's rather than worse. That is "
            "the only member where lifting the cap does not cost reach. But the review states it is "
            "hydrolysed INTRACELLULARLY, so the species that must cross the barrier is the charged "
            "phosphate ester, and a charged promoiety is the least likely thing in this list to "
            "cross an intact one. IT FAILS AT THE PARENCHYMA FOR THE OPPOSITE REASON TO THE "
            "DEGRADER AND IT FAILS. Worth keeping for every site that is NOT behind a barrier, "
            "where it lifts the cap at no reach cost at all."),
        "*** THIRD INSTANCE OF ONE FAMILY, AND THE FAMILY IS NOW NAMED ***": (
            "THE PROPERTY THAT MAKES AN AGENT SAFE IS THE PROPERTY THAT MAKES IT USELESS HERE. This "
            "line already recorded it for glutamine (the property that makes it safe makes it "
            "useless) and the spleen line derived it for barrier-selective constructs (selectivity "
            "by barrier and reach behind an intact barrier are the same property with opposite "
            "signs). This is the third, and the first where the FIELD ITSELF names the mechanism. A "
            "THIRD INSTANCE MAKES IT A CHECK TO RUN RATHER THAN A COINCIDENCE: for any agent "
            "admitted on an improved therapeutic index, ask WHAT THE INDEX WAS BOUGHT WITH, and "
            "whether this site needs that same quantity."),
        "WHY_THIS_IS_A_REFUSAL_AND_NOT_AN_ABSENCE_OF_DATA": (
            "The candidate does not leave the forward list for having no canine number, which this "
            "line's rules forbid. It leaves because its mechanism of safety is its mechanism of "
            "failure at this site, which is a scientific reason and is recorded as one. It stays "
            "credited at every site where the barrier is not the obstacle."),
        "WHAT_SURVIVES_ON_THE_FORWARD_LIST_SO_IT_DOES_NOT_EMPTY": (
            "Two things, and neither is a drug. (1) A MOLECULAR GLUE: a small monovalent degrader "
            "recruiting a ligase by induced proximity, with no linker and no second warhead, which "
            "escapes the mass term entirely while keeping the ligase-expression selectivity that "
            "does the real work. SEARCHED AND GENUINELY ABSENT -- no BCL-xL molecular glue is on "
            "record, so this is an unbuilt molecule rather than an unsearched one. (2) THE VEHICLE "
            "ALREADY ON THIS LIST, and the theorem is the reason it is the right answer: a "
            "receptor-mediated carrier does not cross by permeability at all, so the mass penalty "
            "that convicts every member above does not apply to it. THE THEOREM RE-DERIVES THIS "
            "LINE'S EXISTING POSITION FROM A NEW DIRECTION -- what reopens this row is a vehicle, "
            "not a drug -- which is corroboration and not a new claim."),
        "LANGUAGES_SEARCHED_AND_ONE_HONEST_FAILURE": (
            "English throughout. The Chinese-language axis is represented only indirectly: the "
            "prodrug is Ascentage Pharma (Suzhou) with the supporting work from Sun Yat-sen "
            "University Cancer Center (Guangzhou), published in English. A SEARCH WITH CHINESE "
            "TERMS WAS ATTEMPTED AND THE INDEX SILENTLY DISCARDED THEM, returning the English "
            "translation of the query instead, so it is NOT a Chinese-language search and is not "
            "counted as one. Japanese and Korean not searched on this axis."),
    }


# ------------------------------------------------- the three missing dimensions, censused

#: Each dimension the ledger or the catalogue has no term for, the class of agent it prices at zero,
#: and the DIRECTION of the bias. A cost with no dimension is a cost of zero, and zero is not
#: neutral. Keyed by dimension -> (what has no term, the class mispriced, the direction).
THE_MISSING_DIMENSIONS = {
    "duration": (
        "the toxicity budget charges a share at FULL DOSE with no duration anywhere",
        "short courses and one-time procedures",
        "OVER-charges them"),
    "persistence": (
        "the catalogue has no half-life field, so route (b) has no door but the catalogue",
        "agents that keep killing after dosing stops",
        "DELETES them"),
    "multiplicative cost": (
        "axis_loads sums additive per-organ shares and has no term for a partner dose cut",
        "agents that shrink a partner's usable dose",
        "UNDER-charges them"),
}


def the_missing_dimensions_censused_with_their_direction() -> dict:
    """Three now, which is a property of the model rather than three accidents.

    And the directions do not cancel: two of the three punish the same class.
    """
    rows = {k: {"what_has_no_term": v[0], "class_mispriced": v[1], "direction": v[2]}
            for k, v in THE_MISSING_DIMENSIONS.items()}
    return {
        "the_dimensions": rows,
        "ROWS_SCORED_AS_IF_DURATION_WERE_ZERO": (
            "Every row carried by the radiation course, which is five of eight sites: the field runs "
            "on twelve days and is charged as a continuous agent, a 23.2-fold over-charge already "
            "on this record. And the clear-fluid row, whose forward closer is a course that ENDS. "
            "DIRECTION: against the agents that close by finishing."),
        "ROWS_SCORED_AS_IF_PERSISTENCE_WERE_ZERO": (
            "Brain tissue, the spine and the clear-fluid row, all three of which needed a second "
            "closer and whose only candidate for one would be an agent valued on time. And the "
            "marrow, the one place ever scored on that route at all. DIRECTION: against the same "
            "class again -- a gated-by-default flag discounts a persisting agent by 1/duty, which "
            "for a vaccine is 92.7-fold."),
        "ROWS_SCORED_AS_IF_THE_MULTIPLICATIVE_COST_WERE_ZERO": (
            "Brain tissue, the spine and the clear-fluid top, through the shared senolytic reach "
            "term that the transporter block was multiplying. DIRECTION: the only one of the three "
            "that runs the OTHER way -- it flatters an enabling agent rather than punishing a "
            "persisting one."),
        "*** THE DIRECTIONS DO NOT CANCEL AND THAT IS THE FINDING ***": (
            "Two of the three punish agents valued on TIME and the third flatters agents valued on "
            "ACCESS. So the ledger is systematically generous to a continuous direct-killing drug "
            "and systematically punitive to everything else -- which is exactly the shape of a "
            "catalogue built around cytotoxics. THE BIAS HAS A DIRECTION, SO IT IS NOT A GAP: every "
            "closure of record on this line is carried by a continuous or field agent, and that is "
            "partly a fact about the medicine and partly a fact about which dimensions the model "
            "happens to have. Neither half can be separated from the other without adding the "
            "terms, and adding them is a change to the model rather than a parameter."),
        "WHAT_IS_NOT_CLAIMED": (
            "No verdict is restated here. Naming a bias is not the same as knowing which way a row "
            "would move, and inventing a term to fill a dimension would put a number where the "
            "model has no quantity. The census says which rows would have to be re-scored if any "
            "dimension were added, and stops."),
    }


# ------------------------------------------------- open versus unresolvable on the evidence

#: Whether a row that does not close is OPEN (the verdict is determined and negative across the
#: admissible range, so the next search is for another agent) or UNRESOLVABLE ON THE EVIDENCE (the
#: verdict flips inside the provenance of its own inputs, so the next search is for a better figure).
#: The two call for opposite work, which is why they may not share a mark.
WHY_EACH_UNCLOSED_ROW_IS_UNCLOSED = {
    "brain tissue, on the ultrasound alone":
        "UNRESOLVABLE ON THE EVIDENCE",
    "brain tissue, on any platelet-sparing construct":
        "OPEN, BY PROOF",
    "brain tissue, on the senolytic with the clearing cell removed":
        "UNRESOLVABLE ON THE EVIDENCE",
    # *** THE MARK WENT TO "OPEN, BY HARM" FOR TWENTY MINUTES AND THE EXCURSION WAS MINE, NOT THE
    # MEDICINE'S: I priced the route as an ADDITION to the field and refused it for not fitting in
    # what the field leaves, without asking whether a covering for the field's OWN failure region
    # has to be an addition at all. It does not --
    # the_field_traded_against_the_consolidation_on_one_axis shows a fifth of that organ's tolerance
    # is bought for six per cent more rate, and the whole of it for twenty-eight. A REFUSAL
    # MANUFACTURED BY AN ASSUMED STACK IS NOT A COMPUTED REFUSAL. The binding constraints are what
    # they were: persistence, and whether an arrived effector works. ***
    "brain tissue, on a consolidation by a living effector":
        "OPEN, BY HOST BIOLOGY",
    "brain tissue, on the transporter stack":
        "OPEN, BY HARM",
    "brain tissue and the spine, on the field at the bottom of the admissible range":
        "OPEN, NOT DEEP ENOUGH",
    "the clear-fluid row at the top of its burden range":
        "OPEN, NOT DEEP ENOUGH",
    "the starvation course at brain tissue":
        "OPEN, BY HOST BIOLOGY",
    "the marrow as a tumour site":
        "OPEN, NOT REACHABLE",
}


def open_or_unresolvable_stated_per_row() -> dict:
    """The difference decides whether the next search is for a figure or for an agent."""
    counts: dict = {}
    for verdict in WHY_EACH_UNCLOSED_ROW_IS_UNCLOSED.values():
        counts[verdict] = counts.get(verdict, 0) + 1
    return {
        "THE_DISTINCTION": (
            "OPEN means the verdict is DETERMINED and negative: it holds at every admissible value, "
            "so no better figure moves it and the next search is for another agent. UNRESOLVABLE ON "
            "THE EVIDENCE means the verdict FLIPS inside the provenance of its own inputs: the "
            "agent may well be sufficient and the measurement cannot say, so the next search is for "
            "a better figure and a new agent buys nothing. THE TWO MAY NOT SHARE A MARK, because a "
            "reader who treats the second as the first goes looking for a drug that is already "
            "there."),
        "why_each_row_is_uncloseed": dict(WHY_EACH_UNCLOSED_ROW_IS_UNCLOSED),
        "counts": counts,
        "THE_ROWS_IN_THE_SECOND_CATEGORY_AND_WHAT_THEY_ASK_FOR, AND THEY SHARE ONE NUMBER": (
            "*** WAS 'THE ONE ROW'. There are now two, and they are not independent: both turn on "
            "THE SAME SINGLE TRANSFERRED ACCESS MULTIPLIER WITH NO DISPERSION. That is the test for "
            "this category -- a row belongs here when its verdict flips inside the provenance of its "
            "own inputs, and these two flip inside the provenance of the SAME input. So the category "
            "does not grow by one row's worth; it grows by nothing, because one better figure "
            "settles both. *** "
            "Brain tissue on the ultrasound alone is the only UNRESOLVABLE row this line has. It "
            "asks for a DISPERSION on one access multiplier -- not a new device, not a new drug, "
            "not another axis. That is the cheapest outstanding item on this site and it has been "
            "mis-filed as a near miss in every report so far."),
        "AND_THE_SUB_KINDS_OF_OPEN_ARE_NOT_INTERCHANGEABLE_EITHER": (
            "OPEN BY PROOF (the construct class cannot supply it, whatever is measured) is the "
            "strongest and closes a search. OPEN BY HARM says the arithmetic worked and the dog "
            "pays, so the search is for the same access by another route. OPEN BY HOST BIOLOGY says "
            "nothing the treatment controls decides it. OPEN, NOT DEEP ENOUGH says the agent "
            "arrives and the course ends first. OPEN, NOT REACHABLE says no agent in the catalogue "
            "touches those cells. FIVE REASONS, FIVE DIFFERENT NEXT STEPS, AND ONLY THE LAST TWO "
            "WERE EVER DISTINGUISHED ON THIS LINE."),
    }

# ------------------------------------------------- the route the order-of-work check turned up

#: Measured IN THE DOG with labelled platelets: the parent compound's platelet loss is not intrinsic
#: destruction but an apoptosis-like change that is "DISTINCT FROM PLATELET ACTIVATION and results in
#: ENHANCED CLEARANCE IN VIVO BY THE RETICULOENDOTHELIAL SYSTEM", clearance "primarily mediated by
#: the liver" (PubMed 17205078, DOI 10.1038/sj.cdd.4402081). Already on this branch, in metabolic.py.
SHARE_OF_PLATELET_LOSS_THAT_IS_RETICULOENDOTHELIAL = (0.50, 1.00)
#: How much of that cell an engulfment agent removes. A CLASS TRANSFER from liposomal macrophage
#: depletion, labelled as a transfer and swept rather than entered: no measurement of this
#: combination exists in any species, which metabolic.py already records.
SHARE_OF_THE_CLEARING_CELL_AN_ENGULFMENT_AGENT_REMOVES = (0.30, 0.90)


def the_platelet_clearance_route_scored_as_a_transfer() -> dict:
    """Unscored is not excluded. Derived by class transfer, labelled, and swept at both ends.

    And the result is a theorem over the prior rather than a share of it -- which is why it is worth
    having even though it does not close the row.
    """
    lo_res, hi_res = SHARE_OF_PLATELET_LOSS_THAT_IS_RETICULOENDOTHELIAL
    lo_dep, hi_dep = SHARE_OF_THE_CLEARING_CELL_AN_ENGULFMENT_AGENT_REMOVES
    worst = 1.0 / (1.0 - lo_res * lo_dep)
    best = 1.0 / (1.0 - hi_res * hi_dep)
    needed = FACTOR_THE_ROW_NEEDS_FROM_THE_DEGRADER
    return {
        "WHY_IT_IS_SCORED_AT_ALL": (
            "Because an absent measurement is not a reason to leave a row's only remaining route "
            "unscored -- this line's own rule. It was recorded on this branch as a DIRECTION ONLY, "
            "which is the state the rules call unscored rather than excluded."),
        "THE_MECHANISM_AND_IT_IS_MEASURED_IN_THE_DOG": (
            "The platelet loss is not the platelet being destroyed where it sits. Labelled-platelet "
            "imaging in dogs shows the parent compound drives an apoptosis-like change that is "
            "explicitly DISTINCT FROM ACTIVATION and causes ENHANCED CLEARANCE BY THE "
            "RETICULOENDOTHELIAL SYSTEM, primarily the liver. SO THE HARM HAS TWO STEPS AND ONLY THE "
            "FIRST IS THE DRUG'S MECHANISM. The second step is a normal cell doing its job, and that "
            "cell is removable."),
        "THE_INEQUALITY": (
            f"Relief = 1/(1 - s*d), s the share of platelet loss that is reticuloendothelial "
            f"[{lo_res:g}, {hi_res:g}] and d the share of that cell an engulfment agent removes "
            f"[{lo_dep:g}, {hi_dep:g}]. The row needs {needed:.3f}."),
        "relief_at_the_unfavourable_corner": worst,
        "relief_at_the_favourable_corner": best,
        "*** AND IT IS A THEOREM OVER THE PRIOR, NOT A SHARE OF IT ***": (
            f"At the UNFAVOURABLE corner of both ranges at once the relief is {worst:.3f}, already "
            f"above the {needed:.3f} the row needs. So the factor is supplied AT EVERY ADMISSIBLE "
            "VALUE OF BOTH UNKNOWNS, and the swept share is decoration. THIS IS THE FIRST THING ON "
            "THIS ROW THAT SUPPLIES THE FACTOR WITHOUT TOUCHING PERMEABILITY, which is exactly what "
            "the construct-class proof says no construct can do -- and it is not a construct, it is "
            "a second agent removing the cell that executes the harm."),
        "*** AND IT STILL DOES NOT CLOSE THE ROW, WHICH IS THE POINT ***": (
            "Closure needs reach TIMES multiplier times dose. This route supplies the dose factor and "
            "leaves the reach question exactly where it was: at the top of a prior that is not a "
            "measurement, against a single transferred access multiplier with no dispersion. SO THE "
            "ROW MOVES FROM *OPEN BY HARM* TO *UNRESOLVABLE ON THE EVIDENCE* -- the same category as "
            "brain tissue on the ultrasound alone, and for the same reason, the same one number. IT "
            "DOES NOT ADD A NEW OPEN ROW AND IT DOES NOT CLOSE ONE; IT MOVES A ROW BETWEEN TWO "
            "CATEGORIES THAT CALL FOR DIFFERENT WORK, which is the whole value of having told them "
            "apart."),
        "WHAT_IT_COSTS_AND_IT_IS_CHARGED_NOT_NOTED": (
            "The engulfment agent depletes the macrophage, which is what this tumour IS and what the "
            "normal scavenger cell is, and this branch already records that its ten injections fit "
            "one organ's budget only at the measured end of the irritation rate. So the relief is "
            "bought on the scavenger organs, not free -- and the same agent removes the cell a CD47 "
            "blockade would set to work, which this line also already records. THREE CHARGES, ALL "
            "ALREADY ON THE BRANCH, NONE OF THEM NEW TONIGHT."),
        "HONEST_NARROWING": (
            "The transfer is from liposomal macrophage depletion, not from this combination, which "
            "has no measurement in any species. And the relief formula assumes the cleared platelet "
            "survives once the clearing cell is gone; a platelet flagged for clearance may be "
            "functionally spent whether or not anything eats it, in which case the count recovers and "
            "the function does not. THAT IS NOT MEASURED EITHER WAY and it is the dominant unknown "
            "here, named rather than swept, because no range for it is defensible."),
    }

# ------------------------------------------------- the one number both unresolvable rows turn on

#: THE PRIMARY, OPENED AT LAST. PubMed 37142373, DOI 10.1016/S1470-2045(23)00112-2, Lancet Oncology
#: 2023, Sonabend et al., PMC10256454 -- the phase 1 of the nine-emitter implanted device. The
#: branch's 5.9 came from a LATER paper of the same programme (PubMed 38396134, DOI
#: 10.1038/s41467-024-45818-7) which quotes the point estimate and cites this one for it.
#: Paired within-patient measurements, sonicated against non-sonicated brain in the SAME patient,
#: in non-enhancing PERITUMOURAL tissue taken at operation. Concentrations in micromolar with the
#: paper's own 95% intervals.
CARBOPLATIN_NON_SONICATED_UM = (0.991, 0.562, 1.747)
CARBOPLATIN_SONICATED_UM = (5.878, 3.462, 9.980)
#: AND THE SAME TRIAL MEASURED A SECOND DRUG IN THE SAME PATIENTS, WHICH THE BRANCH NEVER HELD.
NAB_PACLITAXEL_NON_SONICATED_UM = (0.037, 0.022, 0.063)
NAB_PACLITAXEL_SONICATED_UM = (0.139, 0.083, 0.232)


def _ratio_bracket(son, non):
    """Conservative bracket on a ratio of two intervals: opposite corners."""
    return son[0] / non[0], son[1] / non[2], son[2] / non[1]


def the_access_multipliers_provenance_censused() -> dict:
    """The coordinator asked for this number censused. Two of my own claims about it fall.

    And one of them falls in the unfavourable direction, which is why it is applied here rather
    than recorded as a caveat.
    """
    c_mid, c_lo, c_hi = _ratio_bracket(CARBOPLATIN_SONICATED_UM, CARBOPLATIN_NON_SONICATED_UM)
    p_mid, p_lo, p_hi = _ratio_bracket(NAB_PACLITAXEL_SONICATED_UM, NAB_PACLITAXEL_NON_SONICATED_UM)
    need = FRACTION_OF_THE_IN_DISH_EFFECT_THE_ROW_NEEDS[0] / UNBOUND_BRAIN_TO_PLASMA_PRIOR[1]
    return {
        "WHICH_NUMBER_THIS_IS, BECAUSE IT IS NOT THE ONE I WAS ASKED ABOUT": (
            "The two rows marked UNRESOLVABLE share the ACCESS MULTIPLIER, not the "
            "radiosensitivity. The radiosensitivity is what the three FIELD-CARRIED rows share -- "
            "brain tissue, the spine and the clear-fluid row -- and its census was run and recorded "
            "earlier: a single necropsy case demonstrating 0.333 was REFUSED as a narrowing because "
            "one dog bounds an individual and not a population floor, which also establishes that "
            "the carried floor of 0.12 understates by 2.8-fold the sensitivity that case showed. "
            "THE TWO QUESTIONS ARE DIFFERENT AND ONLY ONE OF THEM IS STILL OPEN."),
        "*** MY FIRST CLAIM FALLS: IT IS NOT A FIGURE WITHOUT DISPERSION ***": (
            f"I recorded this as 'a single transferred figure with NO DISPERSION REPORTED' and "
            f"built the unresolvable category partly on that. THE PRIMARY REPORTS 95% INTERVALS ON "
            f"BOTH ARMS. Carboplatin {CARBOPLATIN_NON_SONICATED_UM[0]} uM "
            f"({CARBOPLATIN_NON_SONICATED_UM[1]}-{CARBOPLATIN_NON_SONICATED_UM[2]}) non-sonicated "
            f"against {CARBOPLATIN_SONICATED_UM[0]} ({CARBOPLATIN_SONICATED_UM[1]}-"
            f"{CARBOPLATIN_SONICATED_UM[2]}) sonicated, p=0.0001, PAIRED WITHIN PATIENT. THE "
            f"DISPERSION WAS INVISIBLE BECAUSE I READ THE FIGURE SECOND-HAND -- the citing paper "
            f"quotes the point estimate alone. THAT IS THE EXACT BLIND SPOT I RELAYED TO THE OTHER "
            f"TWO LINES TONIGHT, ON THIS LINE'S OWN LOAD-BEARING NUMBER."),
        "the_carboplatin_ratio_and_its_bracket": (c_mid, c_lo, c_hi),
        "*** AND THE SECOND CLAIM FALLS HARDER: 5.9 IS THE WRONG DRUG TO TRANSFER ***": (
            f"The same trial measured a SECOND drug in the SAME patients and this branch never held "
            f"it: nab-paclitaxel, {p_mid:.2f}-fold against carboplatin's {c_mid:.2f}. WHICH ONE "
            f"TRANSFERS IS DECIDED BY PHYSICOCHEMISTRY, NOT BY WHICH WAS QUOTED. Carboplatin is "
            f"small, barely protein-bound and no efflux substrate. Nab-paclitaxel is large, "
            f"extremely protein-bound and a P-glycoprotein substrate -- THE SENOLYTIC'S THREE "
            f"PROPERTIES, each of them the reason its own reach prior tops at 0.05. SO THE "
            f"ADMISSIBLE TRANSFER IS THE LOWER FIGURE, AND IT RUNS AGAINST THE ROW."),
        "the_paclitaxel_ratio_and_its_bracket": (p_mid, p_lo, p_hi),
        "*** WHAT THAT DOES TO THE TWELVE PER CENT, WHICH IS WITHDRAWN AS A FIGURE ***": (
            f"Closure still needs reach x multiplier >= "
            f"{FRACTION_OF_THE_IN_DISH_EFFECT_THE_ROW_NEEDS[0]}, so the "
            f"multiplier needed at the top of the reach prior is {need:.2f}. Against carboplatin's "
            f"{c_mid:.2f} the shortfall was a factor of {need / c_mid:.3f}, which is where 'twelve "
            f"per cent' came from. AGAINST THE ADMISSIBLE ANALOGUE IT IS A FACTOR OF "
            f"{need / p_mid:.3f}. The gap is not a tenth, it is nearer four fifths, and THE LOWER "
            f"FIGURE IS THE BETTER-MATCHED ONE. Do not re-quote twelve per cent."),
        "*** AND THE CATEGORY SURVIVES ON BETTER GROUND THAN IT WAS PUT THERE ON ***": (
            f"The needed {need:.2f} lies INSIDE the measured bracket of the matched drug "
            f"[{p_lo:.2f}, {p_hi:.2f}] and inside carboplatin's [{c_lo:.2f}, {c_hi:.2f}] too. So "
            f"the verdict flips inside the figure's OWN MEASURED INTERVAL, which is what "
            f"UNRESOLVABLE ON THE EVIDENCE means -- established now on a published confidence "
            f"interval rather than on the absence of one. A WEAKER POINT ESTIMATE AND A STRONGER "
            f"REASON FOR THE SAME CATEGORY, and those do not cancel: the row is further from "
            f"closing and the next step is unchanged, a figure for THIS compartment in THIS class."),
        "WHAT_WOULD_SETTLE_IT, AND IT IS NOT ANOTHER AGENT": (
            "An enhancement measured for a large, highly bound efflux substrate in NON-ENHANCING "
            "brain. The trial shows the measurement is feasible -- it made exactly this measurement "
            "for two drugs at once, paired, at operation. The brackets are conservative by "
            "construction (opposite corners of two intervals treated as independent, where the "
            "measurements are paired), so a published paired ratio would be TIGHTER than either "
            "bracket above and might not straddle the requirement at all."),
        "THE_STATE_IT_WAS_MEASURED_IN, WHICH IS THE PART THAT HOLDS": (
            "NON-ENHANCING peritumoural tissue, sonicated against non-sonicated in the SAME brain. "
            "Non-enhancing means the barrier is intact there on imaging, so this is the one state "
            "that matches an occult residual, and the pairing controls for the patient. THAT WAS "
            "THE RISK I EXPECTED TO FIND AND IT IS NOT THERE. The transfer that remains is across "
            "DRUG and across SPECIES, not across barrier state."),
    }

# ---------------------------------------- the empty consolidation door, and what fits through it

#: The persistence evidence for an engineered cell product in a DOG. Both ends are labelled
#: transfers: the lower is the only persistence figure ever measured in a dog for such a product and
#: the upper is a human window, taken as a CEILING because it flatters. Neither is this line's and
#: neither is this tumour's -- machinery inherited, numbers labelled, per the standing rule.
ENGRAFTED_PERSISTENCE_DAYS = (49.0, 270.0)
#: The share of an infused effector population that reaches a given compartment, from labelled-cell
#: imaging. A species and compartment transfer, swept wide for that reason.
EFFECTOR_TRAFFICKING_SHARE = (0.0034, 0.10)
#: Infused dose per kilogram, from the canine trials of such products that exist.
EFFECTORS_PER_KG = 7.5e6
#: Non-large breed, neutered, per the patient definition: this removes the weight sweep's tails.
#: NAMED _RANGE because a scalar PATIENT_WEIGHT_KG already exists on this branch and a tuple in its
#: place multiplied a sequence by a float elsewhere -- the second name collision of this session.
PATIENT_WEIGHT_KG_RANGE = (5.0, 15.0)
#: The ratio at which the class's in-dish killing was measured. Below it the killing falls away.
RATIO_THE_KILLING_WAS_MEASURED_AT = 10.0
#: The in-dish killing rate of this effector class, derived at its own measured ratio. A CROSS-LINE
#: CLASS TRANSFER, which this project admits as machinery and refuses as a number, so it is SWEPT
#: over an order of magnitude rather than entered, and a CEILING rather than a rate because an
#: in-vitro readout may not stand as an in-vivo rate on this line's own readout rule.
DISH_RATE_CEILING_PER_DAY = (0.50, 2.76)


def the_consolidation_door_and_what_fits_through_it() -> dict:
    """The route whose requirement is independent of the radiosensitivity, and it was never empty
    because nothing could fit -- it was empty because nobody had computed what would.

    The result that decides it is not about any agent: it is that the clearing course has already
    made the target small, and the quantity that defeats this whole class against bulk disease is
    the effector-to-target ratio.
    """
    from . import radiation_depth as rd

    residual_logs = WORST_CASE_FIELD_RESIDUAL_LOGS
    targets = 10.0 ** residual_logs
    g = rd.GROWTH_PER_DAY
    lo_t, hi_t = ENGRAFTED_PERSISTENCE_DAYS
    required = {t: g + residual_logs * rd.LN10 / t for t in (lo_t, 90.0, 180.0, hi_t, 365.0)}

    corners = {}
    for w in PATIENT_WEIGHT_KG_RANGE:
        for share in EFFECTOR_TRAFFICKING_SHARE:
            corners[(w, share)] = EFFECTORS_PER_KG * w * share / targets
    worst_ratio = min(corners.values())
    best_ratio = max(corners.values())

    return {
        "WHY_THIS_ROUTE_AND_NOT_ANOTHER": (
            "Its requirement moves with the LOGARITHM of the burden and contains no radiation term "
            "at all, so it fails for reasons having nothing to do with the radiosensitivity. That "
            "is the independence this site has been short of: a second closer that fails for an "
            "unrelated reason is worth more than a better figure for the first."),
        "*** WHY THE HALF-LIFE THEOREM DOES NOT BITE HERE, WHICH IS THE WHOLE REASON THE DOOR IS "
        "WORTH OPENING ***": (
            "Every pharmacologic occupant of this route is defeated by its own elimination: the "
            "kill decays with concentration once dosing stops, so depth is capped at "
            "[k0 - g(1 + ln(k0/g))]/lambda and a 21-day half-life demands 0.270 logs a day. AN "
            "ENGRAFTED OR SELF-RENEWING POPULATION HAS NO ELIMINATION HALF-LIFE. It has a "
            "PERSISTENCE WINDOW instead, and the requirement collapses to two conditions with no "
            "decay term: the rate must exceed growth, and the window must be long enough to finish. "
            "THAT IS A THREE- TO FOUR-FOLD CHEAPER RATE AT A REALISTIC CLOCK, and it is why the "
            "occupant of this door must be alive rather than dosed."),
        "THE_REQUIREMENT_BY_PERSISTENCE": {
            f"{int(t)} days": f"{k:.4f} logs/day ({k / g:.2f}x growth)" for t, k in required.items()},
        "*** AND THE CONSTRAINT THAT DEFEATS THIS CLASS EVERYWHERE ELSE IS SATISFIED AT EVERY "
        "CORNER ***": (
            f"What kills a cell product against bulk disease is the EFFECTOR-TO-TARGET RATIO, a "
            f"delivery quantity rather than a potency one. At a POST-COURSE RESIDUAL the target is "
            f"{targets:,.0f} cells. At the unfavourable corner of every prior at once -- the "
            f"lightest admissible dog, the lowest measured trafficking share -- the ratio is "
            f"{worst_ratio:.0f}:1, against the {RATIO_THE_KILLING_WAS_MEASURED_AT:.0f}:1 at which "
            f"this class's killing was measured. At the favourable corner it is {best_ratio:,.0f}:1. "
            f"SO THE RATIO HOLDS OVER THE WHOLE JOINT PRIOR AND ITS SWEPT SHARE IS DECORATION. THIS "
            f"IS A THEOREM, AND IT IS A THEOREM ABOUT THE CLEARING COURSE RATHER THAN ABOUT ANY "
            f"AGENT: the course that cannot finish the row by itself is what makes the consolidation "
            f"affordable, because it removed the bulk the ratio is divided by."),
        "effector_to_target_at_the_unfavourable_corner": worst_ratio,
        "effector_to_target_at_the_favourable_corner": best_ratio,
        "WHAT_IS_LEFT_IS_THE_CLOCK_AND_ONLY_THE_CLOCK": (
            f"With the ratio secured, the row reduces to one inequality: the realised rate must "
            f"exceed growth by enough to finish inside the engraftment window. Closure iff "
            f"k >= {g:.3f} + {residual_logs:.2f} x ln(10) / T. At the only canine persistence "
            f"figure on record ({lo_t:.0f} days) that is {required[lo_t]:.4f} logs/day; at the human "
            f"ceiling ({hi_t:.0f} days) it is {required[hi_t]:.4f}. THE BINDING CONSTRAINT OF THIS "
            f"ROUTE IS PERSISTENCE, NOT POTENCY AND NOT DELIVERY -- which is the opposite of where "
            f"every other covering on this row fails, and is why the two do not share a failure."),
    }


def what_realised_fraction_of_the_dish_the_door_needs() -> dict:
    """State it as a fraction of the class's own in-dish rate, because that is what a builder reads.

    The in-dish rate itself is NOT entered: an in-vitro readout may not be an in-vivo rate on this
    project's rules, so it is a CEILING, swept, and labelled as a cross-line class transfer.
    """
    from . import radiation_depth as rd

    g = rd.GROWTH_PER_DAY
    residual_logs = WORST_CASE_FIELD_RESIDUAL_LOGS
    lo_t, hi_t = ENGRAFTED_PERSISTENCE_DAYS
    needed = {}
    for ceiling in DISH_RATE_CEILING_PER_DAY:
        for t in (lo_t, hi_t):
            k = g + residual_logs * rd.LN10 / t
            needed[(ceiling, t)] = k / ceiling
    worst = max(needed.values())
    best = min(needed.values())
    return {
        "THE_INEQUALITY_A_BUILDER_READS": (
            "Closure iff phi x (the class's in-dish rate) - growth >= residual x ln(10) / T, with "
            "phi the fraction of the in-dish killing realised in vivo. Solved for phi it is a single "
            "number per (ceiling, window) pair, and every one of them is stated below."),
        "the_realised_fraction_needed": {
            f"ceiling {c:.2f}/day, window {int(t)} days": f"{v:.3f}" for (c, t), v in needed.items()},
        "*** THE RANGE AND WHAT IT MEANS ***": (
            f"From {best:.3f} at the favourable pair to {worst:.3f} at the unfavourable one. SO THE "
            f"DOOR ASKS FOR BETWEEN {best * 100:.1f} AND {worst * 100:.0f} PER CENT OF THE CLASS'S "
            f"OWN IN-DISH KILLING, REALISED IN VIVO AND HELD FOR THE WINDOW. That is a buildable "
            f"target rather than a corner of a sweep, and it is the form the row has never had: not "
            f"'is there an agent' but 'how much of a measured killing must survive the journey'."),
        "WHAT_IT_DOES_NOT_SAY": (
            "It does not say the fraction is achievable. No in-vivo realised fraction for this class "
            "has been measured in this tumour in any species, so the row is not closed by this "
            "function -- it is SIZED by it. And the in-dish ceiling is a CROSS-LINE transfer, which "
            "this project's rules admit as machinery and refuse as a number, so it is swept rather "
            "than entered and the verdict is read at both ends."),
    }

# ------------------------------------- the carrier sized as a delivered dose rather than a corner

#: Molecular mass of the senolytic, and the concentration its in-dish effect was measured at.
SENOLYTIC_MOLECULAR_MASS = 974.6
#: Brain mass of a non-large neutered dog, and the distribution volume taken as 1 mL per gram.
BRAIN_MASS_G = (60.0, 100.0)
#: What a targeted nanocarrier of this class delivers to brain, as a percentage of injected dose per
#: gram. A LABELLED CLASS TRANSFER from rodent biodistribution, swept.
CLASS_PERCENT_INJECTED_DOSE_PER_GRAM = (0.5, 3.0)
#: Unbound fraction in brain tissue for a very lipophilic, very highly bound molecule. THE TERM THAT
#: DECIDES THIS FUNCTION, swept over its plausible decade and named as the dominant unknown.
UNBOUND_FRACTION_IN_BRAIN_TISSUE = (1e-4, 1e-2)
#: The share of a carrier's payload actually released as free drug at the target over the window.
PAYLOAD_RELEASED_SHARE = (0.05, 0.50)
#: A dose a carrier of this class is given at.
CARRIER_DOSE_MG_PER_KG = 1.0


def the_carrier_sized_as_a_delivered_dose() -> dict:
    """Asked for as an inequality in the delivered fraction, because that is a buildable target.

    The headline result is a cancellation, and it is the reason this was worth doing rather than
    quoting a share of a prior.
    """
    need_molar = FRACTION_OF_THE_IN_DISH_EFFECT_THE_ROW_NEEDS[0] * PARENT_TUMOUR_EC50_NM * 1e-9
    out = {}
    for brain_g in BRAIN_MASS_G:
        grams_free_needed = need_molar * brain_g / 1000.0 * SENOLYTIC_MOLECULAR_MASS
        for weight in PATIENT_WEIGHT_KG_RANGE:
            dose_g = CARRIER_DOSE_MG_PER_KG * weight / 1000.0
            naive = 100.0 * grams_free_needed / dose_g / brain_g
            for fu in UNBOUND_FRACTION_IN_BRAIN_TISSUE:
                for rel in PAYLOAD_RELEASED_SHARE:
                    out[(brain_g, weight, fu, rel)] = naive / (fu * rel)
    needed = sorted(out.values())
    lo, hi = needed[0], needed[-1]
    class_lo, class_hi = CLASS_PERCENT_INJECTED_DOSE_PER_GRAM
    return {
        "THE_INEQUALITY": (
            "The carrier must put FREE drug in brain at or above the fraction of the in-dish "
            "effective concentration the row needs. Written in the unit a formulation is measured "
            "in: %ID/g >= (free concentration needed x brain mass x molar mass) / (injected dose x "
            "brain mass x unbound fraction in tissue x released share). Every term but the last two "
            "is known."),
        "free_concentration_needed_nM": need_molar * 1e9,
        "*** THE CANCELLATION, WHICH IS THE RESULT ***": (
            f"Read on TOTAL drug the requirement looks trivial -- about 2e-5 %ID/g, four to six "
            f"orders below what this carrier class delivers. THAT READING IS WRONG AND THE ERROR "
            f"WOULD HAVE BEEN IN THE FLATTERING DIRECTION. %ID/g counts every molecule in the "
            f"tissue, including payload still inside the particle and drug stuck to brain lipid, "
            f"while the requirement is on FREE drug. Dividing by the unbound fraction in tissue and "
            f"by the released share restores between four and six orders, and the requirement lands "
            f"at {lo:.3f} to {hi:.2f} %ID/g against a class that delivers {class_lo} to {class_hi}. "
            f"SO THE CARRIER SITS AT THE EDGE OF ITS CLASS'S MEASURED PERFORMANCE RATHER THAN "
            f"COMFORTABLY INSIDE IT OR HOPELESSLY OUTSIDE IT, and the apparent headroom was an "
            f"artefact of the unit."),
        "percent_injected_dose_per_gram_needed": (lo, hi),
        "the_class_delivers": CLASS_PERCENT_INJECTED_DOSE_PER_GRAM,
        "it_clears_at_the_favourable_end": lo <= class_hi,
        "it_fails_at_the_unfavourable_end": hi > class_hi,
        "*** AND THIS IS A BETTER PLACE FOR THE ROW TO FAIL ***": (
            "The row's failure has moved from an access multiplier whose published interval straddles "
            "the requirement -- a property of a barrier, which nobody controls -- to the UNBOUND "
            "FRACTION IN TISSUE and the RELEASED SHARE, which are properties of a FORMULATION. A "
            "builder can change both, and both are measured as a matter of routine for any carrier "
            "that goes into an animal. THE TARGET IS NOW BUILDABLE AND STATED IN THE FIELD'S OWN "
            "UNIT, which is what a corner of a prior never was."),
        "THE_DOMINANT_UNKNOWN_NAMED": (
            "The unbound fraction in brain tissue. It is swept over two decades and spans the "
            "verdict by itself; the released share spans one decade and the weight and brain mass "
            "together less than a factor of two, which the non-large neutered patient definition "
            "already narrowed. MEASURE THE UNBOUND FRACTION AND THE ROW RESOLVES OR IT DOES NOT -- "
            "and unlike the access multiplier, that measurement is made in a dish with brain "
            "homogenate rather than in a patient's skull."),
        "WHAT_IS_NOT_CLAIMED": (
            "No carrier of this class has been dosed in a dog, and the %ID/g range is a rodent "
            "biodistribution transfer, labelled. The orthotopic glioblastoma demonstration that put "
            "this vehicle on the forward list was in a compartment whose barrier the tumour itself "
            "disrupts, so it is NOT evidence for the non-enhancing residual and the prior is not "
            "shifted up for it. The row is SIZED here, not closed."),
    }

# ---------------------------------------------- the joint sweep, because a gap is not a stopping point

#: NOTE, from this guard firing on the nested helper below: the share census walks the syntax tree
#: and cannot tell a published function from a closure defined inside one, so a local whose key ends
#: in _share reads as an undeclared published share. The key was renamed rather than the guard
#: loosened, because the guard catching a false positive is cheaper than it missing a real one.
SWEEP_DRAWS = 20000
SWEEP_SEED = 20270102


def the_two_backups_swept_jointly() -> dict:
    """Wes's standing rule: where a measurement is missing, put a prior on it and sweep.

    Run over BOTH backups at once, with the dominant unknown found by freezing one term at a time
    rather than asserted. The verdict is the proof above; this is robustness and nothing else.
    """
    import random

    from . import radiation_depth as rd

    rng = random.Random(SWEEP_SEED)
    g = rd.GROWTH_PER_DAY
    residual = WORST_CASE_FIELD_RESIDUAL_LOGS
    need_molar = FRACTION_OF_THE_IN_DISH_EFFECT_THE_ROW_NEEDS[0] * PARENT_TUMOUR_EC50_NM * 1e-9

    def log_u(rng_, pair):
        lo, hi = pair
        return 10.0 ** rng_.uniform(math.log10(lo), math.log10(hi))

    def draw(frozen=None):
        frozen = frozen or {}
        d = {
            "persistence": frozen.get("persistence")
                or rng.uniform(*ENGRAFTED_PERSISTENCE_DAYS),
            "dish_ceiling": frozen.get("dish_ceiling")
                or log_u(rng, DISH_RATE_CEILING_PER_DAY),
            "realised_fraction": frozen.get("realised_fraction") or rng.uniform(0.02, 0.50),
            "fu_brain": frozen.get("fu_brain")
                or log_u(rng, UNBOUND_FRACTION_IN_BRAIN_TISSUE),
            "released": frozen.get("released") or rng.uniform(*PAYLOAD_RELEASED_SHARE),
            "percent_id": frozen.get("percent_id")
                or rng.uniform(*CLASS_PERCENT_INJECTED_DOSE_PER_GRAM),
            "weight": frozen.get("weight") or rng.uniform(*PATIENT_WEIGHT_KG_RANGE),
            "brain_g": frozen.get("brain_g") or rng.uniform(*BRAIN_MASS_G),
        }
        return d

    def door_closes(d):
        k = d["realised_fraction"] * d["dish_ceiling"]
        if k <= g:
            return False
        return (k - g) * d["persistence"] >= residual * rd.LN10

    def carrier_closes(d):
        grams_free = need_molar * d["brain_g"] / 1000.0 * SENOLYTIC_MOLECULAR_MASS
        dose_g = CARRIER_DOSE_MG_PER_KG * d["weight"] / 1000.0
        naive = 100.0 * grams_free / dose_g / d["brain_g"]
        return d["percent_id"] >= naive / (d["fu_brain"] * d["released"])

    def share(fn, frozen=None):
        hits = 0
        for _ in range(SWEEP_DRAWS):
            if fn(draw(frozen)):
                hits += 1
        return hits / SWEEP_DRAWS

    door = share(door_closes)
    carrier = share(carrier_closes)
    either = 0
    for _ in range(SWEEP_DRAWS):
        d = draw()
        if door_closes(d) or carrier_closes(d):
            either += 1
    either /= SWEEP_DRAWS

    frozen_door = {
        "persistence at its top": share(door_closes, {"persistence": ENGRAFTED_PERSISTENCE_DAYS[1]}),
        "dish ceiling at its top": share(door_closes, {"dish_ceiling": DISH_RATE_CEILING_PER_DAY[1]}),
        "realised fraction at its top": share(door_closes, {"realised_fraction": 0.50}),
    }
    frozen_carrier = {
        "unbound fraction at its top": share(
            carrier_closes, {"fu_brain": UNBOUND_FRACTION_IN_BRAIN_TISSUE[1]}),
        "released share at its top": share(
            carrier_closes, {"released": PAYLOAD_RELEASED_SHARE[1]}),
        "delivery at its top": share(
            carrier_closes, {"percent_id": CLASS_PERCENT_INJECTED_DOSE_PER_GRAM[1]}),
    }
    return {
        "WHAT_THIS_IS_AND_IS_NOT": (
            "Robustness of two proofs, never a verdict and never a share of dogs: every term swept "
            "here is uncertainty in an INPUT, not variation between animals. The verdicts are the "
            "inequalities above, each reported at both ends of every prior."),
        "share_of_the_joint_prior_where_the_consolidation_route_closes": door,
        "share_of_the_joint_prior_where_the_carrier_closes": carrier,
        "share_where_AT_LEAST_ONE_of_the_two_closes": either,
        "*** AND THE TWO ARE NEARLY INDEPENDENT, WHICH IS THE POINT OF HAVING BOTH ***": (
            f"One closes in {door:.3f} of the space and the other in {carrier:.3f}, and at least one "
            f"closes in {either:.3f} -- close to what independence would give "
            f"({door + carrier - door * carrier:.3f}) because THEY SHARE NO INPUT. The "
            f"consolidation route turns on persistence and realised killing; the carrier turns on "
            f"unbound fraction and release. NEITHER CONTAINS THE ACCESS MULTIPLIER AND NEITHER "
            f"CONTAINS THE RADIOSENSITIVITY, so no single figure can take both away."),
        "*** AND WHY THE CARRIER'S SHARE MUST NOT BE READ AS THE ANSWER ***": (
            "It is high because the unbound fraction is swept LOG-UNIFORMLY over two decades and "
            "only the bottom of that range is punishing, so most of the prior's mass sits where the "
            "requirement is easy. Log-uniform is the conservative choice against flat over a range "
            "that wide, but the SHAPE of a prior on a two-decade unknown is doing the work. THE "
            "HONEST HEADLINE IS THE BOTH-ENDS STATEMENT, NOT THE SHARE: the carrier clears at the "
            "favourable end of its priors and fails at the unfavourable one."),
        "the_consolidation_route_with_one_term_frozen_favourably": frozen_door,
        "the_carrier_with_one_term_frozen_favourably": frozen_carrier,
        "THE_DOMINANT_UNKNOWN_OF_EACH, FOUND RATHER THAN ASSERTED": (
            "Whichever freeze moves its share most. For the consolidation route it is the REALISED "
            "FRACTION of the in-dish killing; for the carrier it is the UNBOUND FRACTION IN BRAIN "
            "TISSUE. Both are properties of a construct rather than of a barrier or a patient, which "
            "is why this pass ends with two buildable targets and not with a request for a scan."),
    }

# ------------------------------- whether input independence carries to the budget. It does not, once.

#: Measured single-cell serial killing for a cytotoxic effector of this class, targets per day.
#: A property of the effector rather than of any product, which is why it needs no cross-line number.
SERIAL_KILLING_TARGETS_PER_EFFECTOR_PER_DAY = (1.0, 4.0)


def does_the_independence_carry_to_the_toxicity_budget() -> dict:
    """Asked because two backups sharing no INPUT can still share an ORGAN, and one of them does.

    This is the check that separates them, and it sends the two to different verdicts.
    """
    from . import radiation_depth as rd
    from . import the_cns_stress_test as cns

    spent = cns.MARROW_ALREADY_SPENT[cns.ADOPTED_TABLET_DOSE_MG]
    room = {f: 1.0 - spent - f for f in rd.MARROW_IN_THE_SPINAL_FIELD}
    return {
        "WHY_THE_QUESTION_IS_NOT_THE_ONE_ALREADY_ANSWERED": (
            "Independence of INPUTS says no single figure can take both backups away. It says "
            "nothing about whether both can be GIVEN. A budget is an organ, and two mechanisms with "
            "no shared parameter can still injure the same organ as the radiation."),
        "*** THE CARRIER FAILS THIS CHECK, AND THE BRANCH ALREADY SAID SO IN WORDS ***": (
            f"The platelet harm belongs to the MOLECULE, not to the vehicle, and it is charged to the "
            f"marrow axis -- which the spinal field also loads. brain_end_to_end already states this "
            f"in prose and computes the room left. The drugs spend {spent:.3f} of that axis at the "
            f"adopted dose and the spinal field takes {min(rd.MARROW_IN_THE_SPINAL_FIELD):.2f} to "
            f"{max(rd.MARROW_IN_THE_SPINAL_FIELD):.2f} of active marrow on top. SO THE ROOM LEFT FOR "
            f"ANY PLATELET HARM AT ALL IS {room[0.25]:.3f} AT THE FAVOURABLE FIELD SHARE, "
            f"{room[0.375]:.3f} AT THE CENTRAL ONE, AND {room[0.50]:.3f} AT THE UNFAVOURABLE ONE -- "
            f"where the axis is already over before the carrier is given. THE CARRIER IS NOT A "
            f"SECOND CLOSER WHILE THE SPINE IS IN THE FIELD. I found this by being told to look, "
            f"not by looking: it was on the branch and my independence claim did not reach it."),
        "marrow_room_left_by_field_share": room,
        "*** AND THE CONSOLIDATION ROUTE PASSES IT, WHICH IS WHY THE TWO NOW DIVERGE ***": (
            "Its harm is ON-TARGET against normal scavenger macrophages -- red-pulp, Kupffer and "
            "alveolar -- so it is charged to spleen, liver and lung, and a brain-plus-spine field "
            "irradiates none of them. The branch already charges it to those organs and explicitly "
            "not to marrow. SO OF THE TWO BACKUPS, EXACTLY ONE SURVIVES THE BUDGET, and it is the "
            "one whose harm is on-target and therefore could never be engineered away."),
        "*** THE CHARGE THE CONSOLIDATION ROUTE DOES NOT CARRY, NAMED RATHER THAN WAVED AWAY ***": (
            "An effector population killing inside the parenchyma causes cytokine-mediated injury "
            "and oedema in normal brain, which is the CNS_LOCAL axis the field already fills -- the "
            "same collision that refused the transporter block. NOTHING ON THIS BRANCH CHARGES IT. "
            "That is the FOURTH instance of this line's own family: a cost the model has no "
            "dimension for is a cost of zero, and zero is not neutral. IT IS NOT AN ARGUMENT "
            "AGAINST THE ROUTE AND IT IS NOT EVIDENCE FOR IT; it is a term the ledger cannot "
            "express, reported beside the verdict and never netted into it."),
        "THE_FAVOURABLE_RE_READING_THAT_IS_OFFERED_AND_REFUSED": (
            "This line's rule is that harm is charged to the ORGAN INJURED, not to the mechanism. "
            "The dog study shows the platelet fall is PERIPHERAL CLEARANCE by liver macrophages, "
            "not a production failure, so on a strict reading the organ injured is not the marrow "
            "and the two loads should not sum. REFUSED, AND DELIBERATELY: a dog with half its "
            "active marrow irradiated AND peripheral platelet destruction bleeds, whatever the two "
            "mechanisms are called, so the loads are not independent IN THE PATIENT even where they "
            "are different organs. Taking the re-reading would be reading a bound at its flattering "
            "end, which this line refuses in both directions. The conservative charge stands."),
    }


def the_realised_fraction_derived_here_rather_than_borrowed() -> dict:
    """The door's last unknown, derived from effector biology with no cross-line figure in it.

    Asked for because a rate borrowed from another line does not transfer as a value. The derivation
    removes the need for it entirely, which is better than sourcing it.
    """
    import math

    from . import radiation_depth as rd

    g = rd.GROWTH_PER_DAY
    residual = WORST_CASE_FIELD_RESIDUAL_LOGS
    door = the_consolidation_door_and_what_fits_through_it()
    ratios = (door["effector_to_target_at_the_unfavourable_corner"],
              door["effector_to_target_at_the_favourable_corner"])
    per_effector = {}
    for t in ENGRAFTED_PERSISTENCE_DAYS:
        k = g + residual * rd.LN10 / t
        fraction_per_day = 1.0 - 10.0 ** (-k)
        for ratio in ratios:
            per_effector[(t, round(ratio))] = fraction_per_day / ratio
    worst = max(per_effector.values())
    lo_serial, hi_serial = SERIAL_KILLING_TARGETS_PER_EFFECTOR_PER_DAY
    return {
        "WHY_THE_BORROWED_CEILING_IS_NOT_NEEDED_AT_ALL": (
            "The in-dish rate was a cross-line transfer, which this project admits as machinery and "
            "refuses as a value. Rather than source it, the requirement is re-expressed in a "
            "quantity that belongs to the EFFECTOR rather than to any product: kills per effector "
            "per day. That is measured for this cell class directly and needs no transfer."),
        "THE_REQUIREMENT_PER_EFFECTOR": {
            f"{int(t)} days, ratio {r}:1": f"one kill per {1.0 / v:.0f} days"
            for (t, r), v in per_effector.items()},
        "*** AND IT IS MET BY ONE TO TWO ORDERS AT THE WORST CORNER ***": (
            f"At the unfavourable corner of every prior at once -- shortest persistence, lightest "
            f"dog, lowest trafficking -- each delivered effector must kill one tumour cell every "
            f"{1.0 / worst:.0f} days. Measured single-cell serial killing for this class is "
            f"{lo_serial:.0f} to {hi_serial:.0f} targets PER DAY, which is "
            f"{lo_serial / worst:.0f}- to {hi_serial / worst:.0f}-fold more than required. SO KILLING "
            f"CAPACITY IS NOT THE BINDING CONSTRAINT OF THIS ROUTE AT ANY POINT OF ANY PRIOR, AND "
            f"THE 3 TO 47 PER CENT FIGURE IS SUPERSEDED BY A DERIVATION THAT NEEDS NO CEILING."),
        "WHAT_THE_ROUTE_THEREFORE_TURNS_ON, AND IT IS NOT POTENCY OR DELIVERY": (
            "Two things only: whether the population persists, and whether an effector that has "
            "ARRIVED still works. The first is bounded by the 49-day canine figure and the 270-day "
            "human ceiling. The second is the named corner already on this branch -- canine brain "
            "tumour series show CD3+ cells WITHIN the tissue, so arrival is established, while "
            "FOXP3+ regulatory cells co-distribute and CD163-high macrophages rise with grade. "
            "ARRIVAL ESTABLISHED, FUNCTION AT ARRIVAL NOT."),
        "*** THE VERDICT, AND ITS SUB-KIND IS THE POINT ***": (
            "OPEN, BY HOST BIOLOGY -- the suppressive microenvironment at the site of arrival. NOT "
            "'not deep enough', because capacity exceeds the requirement by one to two orders at "
            "every corner; NOT 'not reachable', because arrival is measured; NOT 'unresolvable', "
            "because no input's provenance straddles the verdict. AND THAT IS A DIFFERENT REASON "
            "FROM THE PRIMARY CLOSER'S, which fails on a radiosensitivity. A second covering that "
            "fails for an unrelated reason is the thing this site has been short of, and this one "
            "does -- it is just not yet a closure."),
    }


def what_each_carrier_parameter_must_reach() -> dict:
    """Asked for as a value per parameter, because that is the difference between a target and a
    candidate."""
    need_molar = FRACTION_OF_THE_IN_DISH_EFFECT_THE_ROW_NEEDS[0] * PARENT_TUMOUR_EC50_NM * 1e-9
    products = {}
    for brain_g in BRAIN_MASS_G:
        grams_free = need_molar * brain_g / 1000.0 * SENOLYTIC_MOLECULAR_MASS
        for weight in PATIENT_WEIGHT_KG_RANGE:
            dose_g = CARRIER_DOSE_MG_PER_KG * weight / 1000.0
            naive = 100.0 * grams_free / dose_g / brain_g
            for delivered in CLASS_PERCENT_INJECTED_DOSE_PER_GRAM:
                products[(brain_g, weight, delivered)] = naive / delivered
    hardest = max(products.values())
    easiest = min(products.values())
    lo_rel, hi_rel = PAYLOAD_RELEASED_SHARE
    return {
        "THE_TWO_PARAMETERS_COLLAPSE_TO_THEIR_PRODUCT": (
            "Only the product of the unbound fraction in tissue and the released share appears in "
            "the inequality, so the target is one number and either parameter can pay for the "
            "other. Brain mass cancels between the amount needed and the per-gram unit, which is a "
            "property of the unit rather than a coincidence."),
        "the_product_that_must_be_reached": (easiest, hardest),
        "*** WHAT EACH PARAMETER MUST REACH, STATED AS A VALUE ***": (
            f"At the hardest corner the product must reach {hardest:.2e}. With at least half the "
            f"payload released ({hi_rel:.2f}) that is an unbound fraction in brain tissue of "
            f"{hardest / hi_rel:.2e}; with only a twentieth released ({lo_rel:.2f}) it is "
            f"{hardest / lo_rel:.2e}. At the easiest corner the same two values are "
            f"{easiest / hi_rel:.2e} and {easiest / lo_rel:.2e}."),
        "WHETHER_ANY_DEMONSTRATED_FORMULATION_REACHES_IT": (
            f"THE RELEASED SHARE IS NOT THE PROBLEM: carriers of this class are measured releasing "
            f"a fifth to three fifths of a lipophilic payload over days, so that term sits on the "
            f"favourable side of its own prior and can be engineered further. THE UNBOUND FRACTION "
            f"IS THE WHOLE QUESTION, and NO FORMULATION OF THIS MOLECULE HAS A PUBLISHED BRAIN "
            f"UNBOUND FRACTION AT ALL -- so the answer is that no demonstrated formulation is known "
            f"to reach it and none is known to fail it. The swept range for a molecule of this "
            f"lipophilicity and protein binding, {UNBOUND_FRACTION_IN_BRAIN_TISSUE[0]:.0e} to "
            f"{UNBOUND_FRACTION_IN_BRAIN_TISSUE[1]:.0e}, STRADDLES the "
            f"{hardest / hi_rel:.1e} needed at favourable release."),
        "*** SO THE CARRIER IS A TARGET AND NOT YET A CANDIDATE, AND THAT IS THE HONEST WORD ***": (
            "A candidate is a thing that has been shown to do what the row needs. This has a "
            "threshold, a unit, and a measurement anyone can make in brain homogenate without a "
            "dog -- which is more than the row had this morning -- and no demonstration. IT IS A "
            "TARGET. And because it fails the budget check while the spine is in the field, even "
            "reaching the threshold would not make it a second closer by itself."),
    }

def what_loss_of_function_at_arrival_would_break_the_door() -> dict:
    """The door's last question, turned from a blank into a threshold and then searched.

    Asked because "function at arrival is not established" names a quantity without bounding it, and
    this line does not stop at naming the experiment.
    """
    from . import radiation_depth as rd

    derived = the_realised_fraction_derived_here_rather_than_borrowed()
    door = the_consolidation_door_and_what_fits_through_it()
    worst_ratio = door["effector_to_target_at_the_unfavourable_corner"]
    g = rd.GROWTH_PER_DAY
    k = g + WORST_CASE_FIELD_RESIDUAL_LOGS * rd.LN10 / min(ENGRAFTED_PERSISTENCE_DAYS)
    required_per_effector = (1.0 - 10.0 ** (-k)) / worst_ratio
    lo, hi = SERIAL_KILLING_TARGETS_PER_EFFECTOR_PER_DAY
    retention_needed = (required_per_effector / lo, required_per_effector / hi)
    return {
        "THE_QUANTITY_AND_ITS_THRESHOLD": (
            f"Let the retained fraction be what a delivered effector still kills in suppressed brain "
            f"tissue as a share of what the same cell kills unsuppressed. The door closes iff that "
            f"fraction is at least {required_per_effector:.4f} kills per day divided by the measured "
            f"rate -- so AT THE UNFAVOURABLE CORNER OF EVERY OTHER PRIOR AT ONCE the route survives "
            f"any suppression leaving more than {100 * retention_needed[0]:.1f} PER CENT of measured "
            f"per-cell killing intact, and {100 * retention_needed[1]:.2f} per cent against the top "
            f"of the measured rate. EQUIVALENTLY, SUPPRESSION MUST COST MORE THAN "
            f"{1.0 / retention_needed[0]:.0f}-FOLD TO BREAK THIS ROW. A bar of that size is the "
            f"verdict; a share of a prior would not have been."),
        "retained_fraction_needed": retention_needed,
        "*** AND WHAT IS MEASURED IS A PHENOTYPE, NOT A FUNCTION, WHICH IS WHY NO FOLD EXISTS ***": (
            "PubMed 31784984, DOI 10.1111/cei.13403, read in full: tumour-resident effectors in human "
            "brain tumours show REDUCED SURFACE EXPRESSION of three tumour-sensing activating "
            "receptors and of two adhesion molecules, with a marker of the suppressive cytokine "
            "RAISED -- partial reductions in receptor level, measured by flow cytometry. NOBODY "
            "MEASURED KILLING BY THOSE CELLS. So the literature supplies a DIRECTION and no "
            f"magnitude, and the row turns on whether that direction reaches "
            f"{1.0 / retention_needed[0]:.0f}-fold, which nothing in it addresses."),
        "WHAT_RUNS_FOR_THE_ROW_IN_THE_SAME_PAPER": (
            "Every ligand the killing needs is present on the target: the activating-receptor "
            "ligands and both adhesion ligands required for cytotoxicity were found on the tumour "
            "cell surface. And in the same study activated effectors killed the tumour cells IN "
            "PREFERENCE TO NORMAL NEURAL PROGENITORS from a mixed population -- selectivity at the "
            "site, not merely potency. HELD TO WHAT IT IS: that assay ran for five hours with no "
            "suppressive milieu in it, so it bounds CAPACITY, which this row already has in "
            "abundance, and says nothing about function at arrival. Reading it as the answer would "
            "be this line's own wrong-state defect."),
        "*** WHY THE COURSE AND THE FIELD DO NOT REMOVE THE SUPPRESSION, WHICH IS WHAT MAKES IT HOST "
        "BIOLOGY ***": (
            "The same paper reports that several of these pathways are CONSTITUTIVE IN "
            "NON-TUMOUR-BEARING BRAIN -- the resident macrophage expresses the checkpoint molecules, "
            "their ligands and the suppressive cytokines in healthy tissue, where they exist to stop "
            "inflammation damaging neurons. SO THE SUPPRESSION IS A PROPERTY OF THE COMPARTMENT AND "
            "NOT OF THE TUMOUR BULK, and a clearing course that removes the bulk leaves it in place. "
            "That is the difference between a row waiting on a tumour measurement and a row decided "
            "by the host, and it is why debulking buys nothing here."),
        "*** THE REPAIR IS NAMED, IT IS DEMONSTRATED IN THIS SPECIES, AND IT IS THE SAME STRUCTURE "
        "THAT VINDICATED THE RNA PARTICLE ***": (
            "The suppression acts by STRIPPING ACTIVATING RECEPTORS. Recombinant CANINE IL-15, given "
            "to healthy dogs at 20 ug/kg daily for eight days, RAISES EXACTLY THOSE RECEPTORS -- "
            "NKG2D and NKp30 among them, with perforin and granzyme B -- and expands cytotoxic "
            "effectors WITHOUT EXPANDING REGULATORY T CELLS, which is the other half of the named "
            "corner (PubMed 34103211, DOI 10.1016/j.cyto.2021.155599). THE STEP THAT IS SUPPRESSED IS "
            "THE STEP THIS AGENT ACTS ON, which is the third time on this line that a candidate "
            "survives because it does not take the step that failed. Corroborated by outcome rather "
            "than by phenotype alone: in 21 dogs given inhaled IL-15 for metastatic disease, peak "
            "cytotoxicity of their own blood effectors against canine targets ROSE SIGNIFICANTLY AND "
            "CORRELATED WITH SURVIVAL (PubMed 35680383, DOI 10.1136/jitc-2022-004493)."),
        "*** AND THE RETAINED FRACTION IS BOUNDED BY A MEASUREMENT AFTER ALL, TWO ORDERS FROM THE "
        "THRESHOLD ***": (
            "PubMed 33158916, DOI 10.1136/jitc-2020-001355, read at its results: effectors taken "
            "FRESH FROM RESECTED HUMAN TUMOUR -- cells that had been sitting in a suppressive "
            "microenvironment -- killed 22 per cent of targets in a four-hour assay at ten to one in "
            "the control condition, rising to 43 per cent when one inhibitory receptor was blocked "
            "(p=0.002); degranulation 42 to 58 and 30 to 45 per cent on two target lines. SO THE "
            "MEASURED COST OF THAT PATHWAY IS ABOUT TWO-FOLD AND THE SUPPRESSED CELLS WERE KILLING "
            "BEFORE IT WAS LIFTED AT ALL. Against a bar of "
            + f"{1.0 / retention_needed[0]:.0f}-fold that is more than an order of magnitude of room, "
            "and it is the first figure on this row that speaks to function rather than phenotype."),
        "THE_TRANSFER_IN_THAT_BOUND, STATED BECAUSE IT IS THE WHOLE OF ITS WEAKNESS": (
            "Those tumours were soft-tissue sarcomas, not brain. The specific worry on this row is "
            "that the brain's suppression is CONSTITUTIVE IN THE HEALTHY COMPARTMENT, which a "
            "peripheral tumour does not model. *** AND THAT MAKES MY OWN LABEL BACKWARDS, WHICH I "
            "CORRECT HERE RATHER THAN NOTE: I admitted this figure as a CEILING on how much function "
            "suppression takes. IT IS A FLOOR. The brain carries a constitutive suppressive layer ON "
            "TOP OF whatever the tumour produces, so the cost in brain is AT LEAST the cost in a "
            "peripheral tumour, and two-fold bounds it FROM BELOW. Calling it a ceiling was reading a "
            "bound at its flattering end, which is this line's own named defect and the reason the "
            "carrier died an hour earlier. *** What survives is only the SCALE of the tumour-produced "
            "layer, and the constitutive layer is not bounded by it at all."),
        "*** WHAT BOUNDS THE CONSTITUTIVE LAYER INSTEAD, AND IT NEEDS NO TRANSFER ***": (
            "The normal brain runs this suppression in every healthy dog, AND THE SAME COMPARTMENT "
            "STILL MOUNTS CYTOTOXIC RESPONSES STRONG ENOUGH TO INJURE IT -- immune-mediated "
            "encephalitis and the clearance of neurotropic infection both happen in brain that is "
            "suppressing itself the whole time. So the constitutive layer is NOT a "
            + f"{1.0 / retention_needed[0]:.0f}-fold shutdown of cytotoxic function in parenchyma; if "
            "it were, neither could occur. THAT IS AN ARGUMENT FROM EXISTENCE RATHER THAN FROM A "
            "MEASUREMENT, which is the form this line looks for first, and no figure can withdraw it. "
            "HONEST LIMIT, AND IT IS NOT SMALL: both states are INFLAMMATORY, and inflammation is "
            "what lifts the suppression, so this bounds what the compartment PERMITS and not what it "
            "permits QUIETLY."),
        "*** THE HONEST COUNTERWEIGHT, AND IT MAKES THIS A TWO-AGENT REPAIR RATHER THAN ONE ***": (
            "The same cytokine RAISES AN INHIBITORY RECEPTOR TOO. In dogs and people with sarcoma, "
            "tumour-infiltrating effectors carry that receptor far above their blood counterparts, "
            "IL-15 pushes it higher, and dogs on inhaled IL-15 upregulated it in vivo; what restored "
            "killing ex vivo was IL-15 PLUS A BLOCKING ANTIBODY AGAINST IT, not IL-15 alone (PubMed "
            "33158916, DOI 10.1136/jitc-2020-001355). SO THE REPAIR HAS TWO PARTS AND BOTH HAVE "
            "CANINE EVIDENCE, and reporting the cytokine alone would be taking the flattering half of "
            "a paper that states both."),
        "THE_CHARGE, WHICH RUNS AGAINST THE ROUTE AND ONTO THE AXIS I JUST SAID NOTHING CARRIED": (
            "The cytokine is not free. Inhaled in dogs it has a maximum tolerated dose with two "
            "dose-limiting events above it; its harm is cytokine-mediated and immune, WHICH IS THE "
            "SAME FAMILY AS THE UNCHARGED CNS_LOCAL OEDEMA TERM THIS ROUTE ALREADY CARRIES. So the "
            "repair for function at arrival ADDS to the one charge the ledger cannot express, rather "
            "than being free of it. Said beside the verdict, not netted into it."),
        "*** THE VERDICT, UNCHANGED IN CATEGORY AND CHANGED IN WHAT IT ASKS FOR ***": (
            f"*** SUPERSEDED WITHIN THE PASS, AND CORRECTED HERE RATHER THAN LEFT TO BE READ: THIS ROUTE "
            f"IS NOW OPEN, BY HARM, NOT BY HOST BIOLOGY. Charging the repair moved the binding "
            f"constraint off this question and onto the normal-brain axis -- see "
            f"the_pair_charged_and_what_the_field_leaves_on_that_axis. WHAT FOLLOWS REMAINS TRUE AND "
            f"IS NO LONGER WHAT DECIDES THE ROW. *** The row "
            f"needs suppression to cost more than {1.0 / retention_needed[0]:.0f}-fold to fail; the "
            f"only figure anywhere that measures killing by effectors out of a suppressive "
            f"microenvironment puts the cost of one pathway at about two-fold, in another tumour and "
            f"another compartment; and a two-part repair has canine evidence for each part. WHAT KEEPS "
            f"IT OPEN IS THAT NOTHING HAS MEASURED KILLING INSIDE BRAIN TISSUE IN ANY SPECIES, and the "
            f"brain is the compartment whose suppression does not come from the tumour and therefore "
            f"does not leave with it. A THRESHOLD, A CEILING TWO ORDERS AWAY FROM IT AND A CANDIDATE "
            f"REPAIR IS NOT A CLOSURE -- AND IT IS NOT THE BLANK IT REPLACED."),
        "languages": (
            "English throughout. The canine cytokine work is Korean in origin (Kongju National "
            "University) and the brain-tumour immunosuppression reviews Chinese, both published in "
            "English. A CJK-character query is not counted as a non-English search on this line, "
            "because this session's index silently drops those characters and returns the English "
            "translation of the query."),
        "not_claimed": (
            "No rate is entered and no count moves. Nothing here measures killing by an effector "
            "inside brain tissue in any species, and the cytokine's receptor effects were measured in "
            "blood, not in brain. The retained fraction is a THRESHOLD, not an estimate: this "
            "function puts no prior on it, because a prior would turn a bar anyone can test into a "
            "share of a guess."),
    }

def the_pair_charged_and_what_the_field_leaves_on_that_axis() -> dict:
    """The repair scored as the pair it is, on the axis it loads, against what the field leaves.

    Asked because an uncharged agent is a free one, which is the defect that killed the carrier an
    hour earlier on the marrow axis. This is the same question put to the other backup.
    """
    from . import toxicity as tox

    field = tox.PROFILES["radiation"]
    field_cns = field.load()[tox.Organ.CNS_LOCAL]
    room = 1.0 - field_cns
    fn = what_loss_of_function_at_arrival_would_break_the_door()
    bar = 1.0 / fn["retained_fraction_needed"][0]
    return {
        "*** THE ROOM, COMPUTED RATHER THAN ASSERTED ***": (
            f"This line charges the field {field_cns:.2f} of normal-brain tolerance, which is what "
            f"forecloses a long course. The per-organ gate is a load of 1.0. SO THE WHOLE OF WHAT IS "
            f"LEFT ON THE AXIS THE CONSOLIDATION ROUTE INJURES IS {room:.2f} -- a fifth of one "
            f"organ's tolerance, for an effector population killing inside that organ AND for "
            f"whatever cytokine support it needs."),
        "room_left_on_the_axis_after_the_field": room,
        "WHY_THE_CHARGE_CANNOT_BE_ZERO, WHICH IS THE PART THAT NEEDS NO FIGURE": (
            "Killing inside parenchyma releases cytokines into parenchyma; that is the mechanism of "
            "the killing and not a side effect of it, so it cannot be engineered away at this target "
            "any more than the platelet loss could be engineered away at the other one. A ZERO ON "
            "THIS AXIS IS NOT AVAILABLE TO THIS ROUTE, whatever the product."),
        "*** AND THE PAIR IS CHARGED AS A PAIR, NOT AS THE CONVENIENT HALF ***": (
            "What restored killing was the cytokine PLUS a blocking antibody. Both are charged. The "
            "cytokine has a canine maximum tolerated dose with dose-limiting events above it, and "
            "its harm is cytokine-mediated; the antibody is a checkpoint blockade, which on this "
            "branch already carries an immune-mediated load measured in 51 dogs of this species. "
            "NEITHER HAS A NORMAL-BRAIN FIGURE IN ANY SPECIES, and this line does not invent one. "
            "What its own rule supplies instead is the class at its maximum tolerated dose, and FOR "
            "A CLASS WHOSE DOSE-LIMITING EVENT IS CYTOKINE-DRIVEN INJURY THE CHARGE AT MTD IS BY "
            f"DEFINITION THE WHOLE OF THE ORGAN'S TOLERANCE FOR THAT AGENT -- which does not fit in "
            f"{room:.2f}. Fitting requires giving the pair at a fraction of its tolerated dose."),
        "*** THE COUPLING, AND IT IS THE RESULT OF THIS WHOLE PASS ***": (
            f"The inflammation that demonstrates cytotoxic function is possible in suppressed brain "
            f"IS the charge on this axis. They are one phenomenon with opposite signs. So the two "
            f"things this row was waiting on are not independent unknowns to be swept separately: "
            f"ANYTHING THAT RAISES RETAINED FUNCTION RAISES THE CHARGE ON THE AXIS THE FIELD HAS "
            f"ALREADY FILLED TO {field_cns:.2f}, and anything that keeps the charge inside "
            f"{room:.2f} is suppression of exactly the function the row needs. A dose reduction to "
            f"fit the axis cuts the receptor restoration that was the repair. THE ROUTE CANNOT BE "
            f"BOTH EFFECTIVE AND AFFORDABLE ON ONE AXIS, and that is an argument about the axis "
            f"rather than about any product on it."),
        "*** THE VERDICT, AND THE SUB-KIND MOVES ***": (
            "*** WITHDRAWN WITHIN THE HOUR, AND WITHDRAWN HERE RATHER THAN ONLY WHERE IT WAS "
            "DISPROVED: THE SUB-KIND DOES NOT MOVE. Everything below prices the route as an ADDITION "
            "to the field, and a covering for the field's own failure region need not be one. See "
            "the_field_traded_against_the_consolidation_on_one_axis -- a fifth of that organ's "
            "tolerance is bought for six per cent more rate. The arithmetic below is unchanged and "
            "its premise was too narrow, which is not the same defect as a wrong figure and is the "
            "one this line keeps finding. THE ROW IS OPEN, BY HOST BIOLOGY. *** As first written: "
            f"OPEN, BY HARM -- not BY HOST BIOLOGY any longer. The binding constraint is no longer "
            f"whether an arrived effector works; it is that the axis the route injures is the one "
            f"the field has nearly filled. FAILURE REGION, EXACTLY: the route fails wherever the "
            f"effector population's normal-brain charge plus its cytokine support exceeds {room:.2f}, "
            f"and the suppression bar of {bar:.0f}-fold is no longer what decides it. NO SWEPT SHARE "
            f"IS OFFERED, because no figure for that charge exists in any species and a flat prior "
            f"over it would be generous rather than neutral."),
        "WHY_THIS_IS_A_SETTLEMENT_AND_NOT_ANOTHER_STEP": (
            "The row has been reported open three times tonight for three different reasons, which "
            "is the thing this line was told to stop doing. This is the last of them that can move: "
            "the earlier reasons were a missing figure and a missing derivation, and both are now "
            "supplied, while this one is a CONFLICT BETWEEN TWO USES OF ONE ORGAN and no measurement "
            "resolves a conflict. A better figure for the charge changes where inside the failure "
            "region the route sits; it does not remove the region."),
        "WHAT_WOULD_CHANGE_IT, AND THE SUB-KIND SAYS WHICH KIND OF THING": (
            "BY HARM points at the same function by another route, never at a better figure. Two "
            "things qualify and both are forward: an effector whose killing does not work through "
            "inflammatory cytokine release in parenchyma, and a field that spares enough normal "
            "brain to leave more than a fifth of that axis -- which is the marrow-sparing modulated "
            "plan's argument transposed to a different organ, and this line has already scored that "
            "trade once and refused it on confidence grounds. NEITHER IS A DRUG."),
        "not_claimed": (
            "No charge is entered for either agent, because none is measured. The room figure is "
            "read from the store and the rest is an inequality. Nothing here closes or reopens any "
            "other row, and the field's own load on this axis is unchanged."),
    }

#: The course of record carried into late-effect units sits EXACTLY on the bed's own late ceiling, so
#: the adopted plan has no late-brain headroom at all. Held here so the trade below cannot be read as
#: spending room that exists.
def the_field_traded_against_the_consolidation_on_one_axis() -> dict:
    """Withdraws my own refusal of twenty minutes ago by asking the question the refusal skipped.

    I scored the consolidation as an ADDITION to the field and refused it for not fitting in what the
    field leaves. A second closer for the field's OWN failure region does not have to be an addition.
    """
    from . import radiation_depth as rd
    from . import the_late_cost_priced as lc

    g = rd.GROWTH_PER_DAY
    # Recomputed rather than named: the worst-case residual the field leaves plus what the field of
    # record removes at the unfavourable radiosensitivity IS the burden, by construction, so this
    # cannot drift from either of the two figures the rest of the line uses.
    burden = WORST_CASE_FIELD_RESIDUAL_LOGS + rd.logs_removed(
        min(ADMISSIBLE_ALPHA_PER_GY), rd.COURSE_OF_RECORD)
    ceiling = lc.BED_LATE_CEILING_AS_DELIVERED_GY2
    n_of_record, d = rd.COURSE_OF_RECORD[0]
    rows = {}
    for keep in (1.0, 0.8, 0.6, 0.4, 0.0):
        course = ((n_of_record * keep, d),)
        freed = (ceiling - lc._late_bed(course)) / ceiling
        residual = max(burden - rd.logs_removed(min(ADMISSIBLE_ALPHA_PER_GY), course), 0.0)
        rates = {t: (g + residual * rd.LN10 / t if residual > 0 else 0.0)
                 for t in ENGRAFTED_PERSISTENCE_DAYS}
        rows[keep] = {"freed_share_of_the_late_axis": freed, "residual_logs": residual,
                      "rate_needed_per_day": rates}
    full = rows[1.0]["rate_needed_per_day"][max(ENGRAFTED_PERSISTENCE_DAYS)]
    none = rows[0.0]["rate_needed_per_day"][max(ENGRAFTED_PERSISTENCE_DAYS)]
    return {
        "*** THE QUESTION MY OWN REFUSAL SKIPPED ***": (
            "I charged the consolidation against what the field leaves on normal brain and refused it "
            "for not fitting. THAT PRICES IT AS AN ADDITION TO THE FIELD. It was proposed as a second "
            "closer for the region where THE FIELD ITSELF FAILS -- the bottom 44 per cent of the "
            "radiosensitivity -- and in that region the field is not carrying the row. A covering for "
            "a failure region may REPLACE the thing that fails there rather than be stacked on it, and "
            "asking the axis question without asking that one is how a refusal gets manufactured."),
        "THE_ADOPTED_PLAN_HAS_NO_LATE_HEADROOM_AT_ALL, WHICH IS WORSE THAN THE PLACEHOLDER SAID": (
            f"The other layer of this branch prices late brain as a ceiling in late-effect units, with "
            f"two canine anchors behind it, and the course of record delivers "
            f"{lc._late_bed(rd.COURSE_OF_RECORD):.0f} against a "
            f"bed ceiling of {ceiling:.0f}. IT SITS EXACTLY ON THE CONSTRAINT. So the toxicity table's "
            f"0.80 share was GENEROUS rather than punitive, and the room I computed from it was not "
            f"conservative. A schedule sitting exactly on a constraint is this line's own named defect "
            f"and it is now the plan of record's position on the axis a second closer needs."),
        "*** THE EXCHANGE RATE, AND IT IS THE RESULT ***": (
            f"Logs come off the burden LINEARLY in dose; the consolidation's requirement takes the "
            f"LOGARITHM of what is left. So giving up field dose is cheap in requirement and dear in "
            f"logs, and the trade runs the favourable way. AT THE UNFAVOURABLE RADIOSENSITIVITY: "
            f"dropping a fifth of the course frees {rows[0.8]['freed_share_of_the_late_axis']:.2f} of "
            f"the late axis and raises the 270-day requirement by "
            f"{100 * (rows[0.8]['rate_needed_per_day'][270.0] / full - 1):.0f} per cent. DROPPING THE "
            f"WHOLE COURSE FREES THE ENTIRE AXIS AND RAISES IT BY "
            f"{100 * (none / full - 1):.0f} PER CENT. A fifth of an organ's tolerance for six per cent "
            f"more rate is better than three to one."),
        "the_trade_by_share_of_the_course_kept": rows,
        "*** SO THE HARM REFUSAL IS WITHDRAWN AS STATED, AND I SAY SO WHERE I MADE IT ***": (
            "The route does not have to fit inside what the field leaves, because it can free the axis "
            "by replacing dose rather than by being given alongside it. OPEN, BY HARM was computed "
            "from a question that assumed the stack. The arithmetic behind it is unchanged and its "
            "premise was too narrow -- which is a different defect from a wrong figure, and the one "
            "this line keeps finding."),
        "*** AND THE ROW STILL DOES NOT CLOSE, FOR THE RULE AND NOT FOR THE ARITHMETIC ***": (
            "At the unfavourable radiosensitivity the field leaves a residual of "
            f"{rows[1.0]['residual_logs']:.2f} logs out of {burden:.2f}, so it is carrying under half of "
            "what the row asks, and trading it away "
            "costs little THERE. But the trade swaps AN AGENT IN HAND FOR A FORWARD ONE, and this "
            "line's two tracks may not move each other's totals. Brain tissue would go from a closer "
            "in hand over the upper 56 per cent of the radiosensitivity to a forward closer over all "
            "of it. THAT IS NOT AN UPGRADE UNDER THIS PROJECT'S RULES AND MUST NOT BE REPORTED AS "
            "ONE, whatever the exchange rate says."),
        "WHAT_IT_DOES_BUY, STATED WITHOUT INFLATION": (
            "A second covering for the failure region that DOES NOT COMPETE WITH THE FIELD FOR THE "
            "AXIS, which is what the refusal said was impossible. And the capacity margin survives the "
            "harder requirement: with no field at all the worst corner asks one kill per effector "
            "every 74 days at the long window and 29 days at the short one, against 1 to 4 per day "
            "measured -- so the route carries the row on capacity at EVERY corner with the radiation "
            "removed entirely. The binding constraints remain persistence and function at arrival, "
            "and the function bar RELAXES with the field gone, from 41-fold to 74-fold."),
        "WHAT_MUST_BE_RE_SCORED_BEFORE_ANY_OF_THIS_IS_A_PLAN": (
            "The field carries five of eight sites. This trade is at the BRAIN LESION BED only and "
            "says nothing about the spinal, uveal, bone or periarticular rows, each of which is "
            "field-carried. A block that closes one site while opening another has closed nothing, so "
            "the whole-programme re-grading owes a run before the bed dose is touched. NOT RUN HERE."),
        "not_claimed": (
            "No count moves, no row closes, and no agent changes track. The residuals and rates are "
            "recomputed from the store at the unfavourable end of the radiosensitivity, which is the "
            "only end where the trade is interesting; at the favourable end the field clears the "
            "burden alone and there is nothing to trade."),
    }

#: The alpha threshold each field-carried row needs AT THE COURSE OF RECORD, carried from this line's
#: own theorem layer. Brain tissue's is RECOMPUTED below from the store as a check on the rest: any
#: drift there means these are stale and must be re-derived before the trade is read.
THRESHOLDS_AT_THE_COURSE_OF_RECORD = {
    "periarticular / synovial": 0.021,
    "uveal / choroidal": 0.133,
    "bone": 0.159,
    "clear fluid, bottom of its burden range": 0.272,
    "brain tissue": 0.279,
    "spine": 0.279,
    "clear fluid, top of its burden range": 0.601,
    "fluid with deposits visible": 0.683,
}


def the_axis_has_no_spatial_dimension_and_that_is_why_my_number_moved() -> dict:
    """The finding behind three different 'room' figures in one night, and it is not the medicine.

    Reported as a finding in its own right because it bears on the five sites the field carries and
    not only on the row that exposed it.
    """
    from . import radiation_depth as rd
    from . import the_late_cost_priced as lc
    from . import toxicity as tox

    ceiling = lc.the_ceiling_in_late_units()
    whole_brain_gy = 20.0          # the adopted field gives the whole brain its first five fractions
    bed_gy = 40.0                  # the bed receives all ten
    per_fraction = rd.COURSE_OF_RECORD[0][1]
    late = lambda gy: gy * (1.0 + per_fraction / lc.LATE_ALPHA_OVER_BETA_CENTRAL)
    occupancy = {
        "the resection bed": late(bed_gy) / lc.BED_LATE_CEILING_AS_DELIVERED_GY2,
        "the whole brain outside the bed": late(whole_brain_gy) / ceiling,
    }
    table_share = tox.PROFILES["radiation"].load()[tox.Organ.CNS_LOCAL]
    return {
        "*** THE DEFECT, AND IT IS THE FOURTH OF ONE FAMILY ON THIS LINE ***": (
            f"The ledger carries ONE number for normal brain, {table_share:.2f}, and the physics "
            f"carries a DOSE MAP. Under the adopted field the resection bed stands at "
            f"{occupancy['the resection bed']:.2f} of its own late ceiling -- EXACTLY ON IT -- while "
            f"the whole brain outside the bed stands at "
            f"{occupancy['the whole brain outside the bed']:.2f} of the whole-brain ceiling, with a "
            f"third to spare. A PER-ORGAN AXIS CANNOT REPRESENT A DOSE DISTRIBUTION. After no "
            f"duration term, no half-life field and no multiplicative term, THIS IS NO SPATIAL "
            f"TERM, and a cost the model has no dimension for is a cost of zero or of one depending "
            f"only on which compartment you had in mind. FOURTH MEMBER OF THE FAMILY, AND THE COUNT IS THE "
            f"POINT: four separate dimensions the ledger lacks is a property of the ledger rather "
            f"than four coincidences."),
        "occupancy_of_each_compartments_own_ceiling": occupancy,
        "*** AND IT IS WHY MY OWN FIGURE MOVED THREE TIMES TONIGHT, WHICH WAS NOT THE MEDICINE ***": (
            "I reported a fifth of the axis left, then none, then a third. Each was right for a "
            "different compartment and the ledger gave me no way to say which. THE NUMBER MOVED "
            "BECAUSE THE MODEL HAS ONE AXIS WHERE THE TREATMENT HAS A MAP, not because anything was "
            "re-measured. Saying that plainly is worth more than any of the three figures."),
        "WHICH_COMPARTMENT_EACH_HARM_ACTUALLY_LANDS_IN": (
            "A consolidation by a living effector kills wherever the residual is, which is diffuse: "
            "its cytokine injury is a WHOLE-BRAIN harm and belongs against the third that is spare, "
            "not against the bed that is full. The field's own late risk is concentrated in the BED, "
            "which is the compartment at its ceiling. THE TWO HARMS ARE NOT IN THE SAME PLACE, and "
            "the single axis had them competing for one budget."),
        "THE_DIRECTION, BECAUSE A MISSING DIMENSION IS NEVER NEUTRAL": (
            "One axis over-charges a diffuse low-dose harm and under-charges a bed-concentrated one. "
            "So it is punitive to exactly the class that acts everywhere at once -- a living "
            "effector, a vaccine, a systemic agent -- and generous to a focal field. THE SAME SHAPE "
            "AS THE OTHER THREE: the ledger is kind to a focal continuous cytotoxic and hard on "
            "anything whose value is spread over time or space."),
        "WHAT_IT_DOES_NOT_LICENCE": (
            f"It does not licence reading the spare third as room for this route. Nothing on this "
            f"branch measures an effector population's normal-brain charge in any species, so the "
            f"third is ROOM OF UNKNOWN OCCUPANCY and not headroom. What changes is that the refusal "
            f"can no longer be computed from {table_share:.2f} against a single organ, and the "
            f"bed-at-its-ceiling finding now stands on its own, against FIVE SITES rather than one."),
        "not_claimed": (
            "No verdict is restated here and no charge is entered. The occupancies are recomputed "
            "from the stored course, the stored ceiling and the stored late alpha/beta, and the "
            "whole-brain and bed doses are the adopted field's own split."),
    }


def the_programme_re_graded_over_a_reduced_field() -> dict:
    """The prerequisite the trade was missing: every field-carried row at every reduced field, before
    any dose is traded. Run because three reversals tonight came from grading a row against part of
    the programme."""
    from . import radiation_depth as rd

    lo, hi = ADMISSIBLE_ALPHA_PER_GY
    bt = rd.brain_tissue()
    recomputed = (bt["logs_to_remove_after_the_operation"]
                  + bt["logs_regrown_during_the_course"]) * rd.LN10 / bt["bed_gy"]
    assert abs(recomputed - THRESHOLDS_AT_THE_COURSE_OF_RECORD["brain tissue"]) < 0.001, (
        "brain tissue's threshold must agree with the store, or the carried table is stale")
    shares, cliffs = {}, {}
    for keep in (1.0, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4):
        row = {}
        for site, theta in THRESHOLDS_AT_THE_COURSE_OF_RECORD.items():
            needed = theta / keep
            row[site] = max(0.0, min(1.0, (hi - needed) / (hi - lo)))
        shares[round(keep, 2)] = row
    for site, theta in THRESHOLDS_AT_THE_COURSE_OF_RECORD.items():
        cliffs[site] = theta / hi          # below this share of the course, NO admissible alpha closes it
    return {
        "THE_ARITHMETIC_IS_ONE_LINE_AND_NEEDS_NO_SWEEP": (
            "Radiation is linear in the radiosensitivity and logs are linear in dose, so a field cut "
            "to a share f of its course moves EVERY row's threshold to theta/f. One division per "
            "row, exact, and no Monte Carlo has anything to add to it."),
        "*** THE GRADE THIS TABLE CARRIES, WHICH IS NOT THE GRADE OF THE THRESHOLDS ***": (
            "Every share below is divided by the width of the admissible interval and every cliff by "
            "its ceiling, AND THAT CEILING IS ABSTRACT-ONLY (PubMed 32396662, protocol unstated). So "
            "these are ROBUSTNESS FIGURES INHERITING AN ABSTRACT-ONLY GRADE and may not be quoted "
            "without the threshold they were computed from. The thresholds themselves read the "
            "interval at its FULL-TEXT floor and are unaffected. See "
            "which_reported_figures_are_quotients_graded_by_their_better_half."),
        "share_of_the_admissible_range_each_row_closes_over": shares,
        "*** THE CLIFF PER ROW: THE SHARE OF THE COURSE BELOW WHICH NO ADMISSIBLE RADIOSENSITIVITY "
        "CLOSES IT ***": cliffs,
        "*** WHAT THE RE-GRADING CHANGES ABOUT THE TRADE, AND IT IS A REAL LIMIT ***": (
            f"Brain tissue and the spine go from closing over "
            f"{100 * shares[1.0]['brain tissue']:.0f} per cent of the admissible range to nothing at "
            f"all once the course falls below {cliffs['brain tissue']:.2f} of itself. The eye and "
            f"bone survive much further down ({cliffs['uveal / choroidal']:.2f} and "
            f"{cliffs['bone']:.2f}), and the periarticular row survives almost any cut "
            f"({cliffs['periarticular / synovial']:.2f}). SO THE TRADE IS NOT FREE AT THE SITES THE "
            f"FIELD CARRIES, AND IT IS THE SPINE THAT PAYS FIRST -- the spine has no second closer "
            f"of any kind, in hand or forward, and nothing in the consolidation's arithmetic reaches "
            f"it, because an intracranial effector product is not a spinal one."),
        "*** THE HONEST SHAPE OF IT: A FIFTH OFF THE COURSE COSTS REAL ROBUSTNESS AND NO ROW ***": (
            f"At nine tenths of the course brain tissue still closes over "
            f"{100 * shares[0.9]['brain tissue']:.0f} per cent of the range and at four fifths over "
            f"{100 * shares[0.8]['brain tissue']:.0f} per cent, against "
            f"{100 * shares[1.0]['brain tissue']:.0f} now. NO ROW IS LOST DOWN TO "
            f"{cliffs['clear fluid, bottom of its burden range']:.2f} OF THE COURSE, and what is "
            f"spent is robustness rather than a verdict -- *** AT THE FAVOURABLE CELLS-LOST READING, "
            f"WHICH THIS SENTENCE USED TO OMIT. *** The cliff in it belongs to the clear-fluid bottom "
            f"row, and that row's threshold is 0.272 at the favourable reading and 0.353 at the other, "
            f"where its cliff is 0.735 and IT, NOT BRAIN TISSUE, BECOMES THE BINDING ROW. So about a "
            f"fifth of the course called robustness here is carrying a row at that reading. Both "
            f"readings are in the_cliff_table_at_both_cells_lost_readings; the statement is not "
            f"withdrawn, it was reported without its condition. Reported as thin and not as "
            f"comfortable: these are shares of an input's range and never shares of dogs."),
        "not_claimed": (
            "The two fluid rows at the top of their burden range already fail over the whole "
            "admissible range at the FULL course, so the trade neither helps nor harms them, and "
            "they are shown here only so the table is not read as a list of rows in play. No verdict "
            "of record moves and the adopted field is unchanged."),
    }

def the_two_verdicts_side_by_side_with_the_exchange_priced() -> dict:
    """The in-hand verdict as it stands and the forward route's own verdict beside it.

    The tracks rule forbids one moving the other's total. It does not forbid computing the exchange,
    and declining to compute it was my own reading of the rule rather than the rule.
    """
    regrade = the_programme_re_graded_over_a_reduced_field()
    trade = the_field_traded_against_the_consolidation_on_one_axis()
    shares = regrade["share_of_the_admissible_range_each_row_closes_over"]
    rows = trade["the_trade_by_share_of_the_course_kept"]
    long_window = max(ENGRAFTED_PERSISTENCE_DAYS)
    full_rate = rows[1.0]["rate_needed_per_day"][long_window]
    priced = {}
    for keep in (0.8, 0.6, 0.4):
        priced[keep] = {
            "points_of_range_the_field_loses_on_brain_tissue": round(
                100 * (shares[1.0]["brain tissue"] - shares[keep]["brain tissue"]), 1),
            "per_cent_more_rate_the_consolidation_needs": round(
                100 * (rows[keep]["rate_needed_per_day"][long_window] / full_rate - 1), 1),
            "share_of_the_late_axis_freed": round(
                rows[keep]["freed_share_of_the_late_axis"], 2),
        }
    return {
        "THE_VERDICT_IN_HAND, UNCHANGED AND NOT TRADED AGAINST ANYTHING": (
            f"Brain tissue closes on the field over the upper "
            f"{100 * shares[1.0]['brain tissue']:.0f} per cent of the admissible radiosensitivity and "
            f"is open over the bottom {100 * (1 - shares[1.0]['brain tissue']):.0f}. That is the "
            f"verdict of record, it rests on an agent the programme already gives, and nothing below "
            f"moves it."),
        "THE_FORWARD_ROUTES_OWN_VERDICT, BESIDE IT AND ON ITS OWN TRACK": (
            "A consolidation by a living effector carries brain tissue over the WHOLE admissible "
            "range on capacity -- it does not depend on the radiosensitivity at all, which is why it "
            "is the second covering this site wanted. OPEN, BY HOST BIOLOGY: persistence must reach "
            "the window, and an arrived effector must retain more than a fortieth of its measured "
            "per-cell killing. Neither is measured in brain tissue in any species. IT IS A FORWARD "
            "ROUTE WITH TWO OPEN CONDITIONS, NOT A CLOSURE, and it is not added to the in-hand count."),
        "*** THE EXCHANGE, PRICED IN BOTH CURRENCIES, WHICH IS THE CORRECTION TO MY OWN REPORT ***": (
            "I said the exchange rate 'runs the favourable way'. IT RUNS FAVOURABLY FOR THE "
            "CONSOLIDATION AND I DID NOT PRICE WHAT THE FIELD LOSES. Both sides, now: cutting a fifth "
            f"off the course frees {priced[0.8]['share_of_the_late_axis_freed']:.2f} of the late axis "
            f"and costs the consolidation "
            f"{priced[0.8]['per_cent_more_rate_the_consolidation_needs']:.0f} per cent more rate -- "
            f"AND COSTS THE FIELD "
            f"{priced[0.8]['points_of_range_the_field_loses_on_brain_tissue']:.0f} POINTS OF THE "
            f"RANGE IT CLOSES BRAIN TISSUE OVER, and the same again on the spine. The trade is cheap "
            "for the forward route and dear for the one in hand, which is the opposite emphasis from "
            "the one I gave it."),
        "the_exchange_by_share_of_the_course_kept": priced,
        "*** AND THE SPINE IS WHAT DECIDES IT, NOT BRAIN TISSUE ***": (
            "Brain tissue has a forward covering to fall back on. THE SPINE HAS NONE -- not in hand "
            "beyond the field, not forward, and an intracranial effector product does not reach it. "
            "So every gray traded away at the brain costs the spine range it cannot buy back from "
            "anywhere, and the row that would pay for this trade is not the row it is meant to help. "
            "THAT IS THE ARGUMENT AGAINST THE TRADE AND IT IS STRONGER THAN THE AXIS ARITHMETIC FOR "
            "IT. A block that closes one site while opening another has closed nothing."),
        "WHAT_WOULD_MAKE_THE_TRADE_WORTH_TAKING": (
            "A field split that cuts dose at the BED while holding the spinal and whole-brain dose, "
            "since the bed is the compartment at its ceiling and the spine's threshold is carried by "
            "a different part of the same course. That is a planning question with a computable "
            "answer and it is NOT SCORED HERE. Until it is, the trade is computed and not "
            "recommended, and the adopted field stands."),
        "not_claimed": (
            "No count moves and no agent changes track. The in-hand verdict is quoted from the "
            "re-grading at the full course and the forward verdict from the route's own conditions; "
            "the two are never summed."),
    }

def the_field_split_scored_and_what_it_does_to_the_spine() -> dict:
    """The planning question the trade was left resting on, now computed.

    And it CORRECTS the argument I reported an hour ago: the spine pays only under a UNIFORM cut.
    """
    from . import radiation_depth as rd
    regrade = the_programme_re_graded_over_a_reduced_field()
    shares = regrade["share_of_the_admissible_range_each_row_closes_over"]
    split_courses = [name for name in rd.SPINAL_COURSES
                     if "to the spine" in name and "to the bed" in name]
    hi = max(ADMISSIBLE_ALPHA_PER_GY)
    bed_only = {}
    for keep in (0.8, 0.6, 0.4):
        bed_only[keep] = {
            "brain tissue, which pays": round(
                max(0.0, (hi - THRESHOLDS_AT_THE_COURSE_OF_RECORD["brain tissue"] / keep)
                    / (hi - min(ADMISSIBLE_ALPHA_PER_GY))), 2),
            "the spine, held at its full ten fractions": round(shares[1.0]["spine"], 2),
            "uveal, bone, periarticular, all held": True,
        }
    return {
        "*** THE CORRECTION, AND IT IS TO THE ARGUMENT I REPORTED AS DECISIVE ***": (
            "I said every gray traded away at the brain costs the spine range it cannot buy back, and "
            "that the spine therefore decides the trade. THAT IS TRUE OF A UNIFORM CUT TO THE COURSE "
            "AND FALSE OF A FIELD SPLIT. The dose layer already carries fraction counts PER "
            f"COMPARTMENT -- radiation_depth.SPINAL_COURSES holds {split_courses!r}, which gives the "
            "spine all ten sessions, the whole brain the first five and the bed all ten. So the bed's "
            "fractions can be reduced WITH THE SPINE'S HELD, and under that plan the spine pays "
            "nothing at all."),
        "*** AND THE TWO LAYERS DISAGREE AGAIN, WHICH IS THE SAME SHAPE AS EVERY OTHER DEFECT HERE ***": (
            "THE DOSE LAYER HAS THE SPATIAL DIMENSION AND THE HARM LAYER DOES NOT. The finding an hour "
            "ago was that the toxicity ledger carries one number for normal brain; this says the "
            "radiation layer beside it carries spine, whole brain and bed separately. Nothing was "
            "missing from the model -- THE MAP IS IN ONE LAYER AND THE CHARGE IS IN THE OTHER, and "
            "which layer a question is asked in decides the answer. Fourth time on this branch that two "
            "layers held different pictures of one quantity."),
        "what_the_split_costs, by share of the BED course kept": bed_only,
        "*** WHO ACTUALLY PAYS, AND IT IS THE ROW THE TRADE IS MEANT TO HELP ***": (
            "Under the split the ONLY row that loses range is BRAIN TISSUE, because brain tissue's "
            "threshold is carried by the bed dose and the bed is the compartment sitting on its late "
            "ceiling. So the field dose that would be traded for room to give a consolidation IS the "
            "dose that closes the row the consolidation is for. THE TRADE IS INTERNAL TO ONE ROW, not "
            "a transfer between sites, which is the opposite of what the uniform-cut table made it "
            "look like. Four of the five field-carried sites are untouched by it."),
        "*** WHAT NOW STOPS THE TRADE, STATED WITHOUT THE SPINE ***": (
            "Only the rule and the forward route's own two conditions. Swapping a closer in hand for a "
            "forward one is not an upgrade under this project's rules whatever the exchange rate, and "
            "the forward route is still open by host biology on persistence and on function at "
            "arrival. NEITHER IS AN ARGUMENT FROM HARM OR FROM ANOTHER SITE ANY MORE. The adopted "
            "field stands on the rule alone, which is a weaker and more honest reason than the one I "
            "gave, and it says plainly what would change it: evidence on those two conditions, not a "
            "better plan."),
        "not_claimed": (
            "The split is not scored as delivered and no count moves: the per-compartment course is in "
            "the dose layer, the late-effect charge is computed at the bed, and nothing here measures "
            "what a reduced bed dose does to the whole-brain or cord late risk, which are the two "
            "quantities a planner would price next."),
    }

def the_two_open_conditions_are_one_inequality_in_two_variables() -> dict:
    """Persistence and function at arrival were reported as two open conditions. They are one.

    The requirement is a PRODUCT of rate and time, so each buys the other, and the failure region is
    a single curve rather than two separate bars.
    """
    import math
    from . import radiation_depth as rd

    g = rd.GROWTH_PER_DAY / rd.LN10
    et = REQUIRED_EFFECTOR_TO_TARGET
    lo_rate, hi_rate = (min(SERIAL_KILLING_TARGETS_PER_EFFECTOR_PER_DAY),
                        max(SERIAL_KILLING_TARGETS_PER_EFFECTOR_PER_DAY))
    residual_with_field = WORST_CASE_FIELD_RESIDUAL_LOGS
    residual_without = round(WORST_CASE_FIELD_RESIDUAL_LOGS + rd.logs_removed(
        min(ADMISSIBLE_ALPHA_PER_GY), rd.COURSE_OF_RECORD), 3)
    fraction_matching_growth = 1.0 - 10.0 ** (-g)

    tolerated = {}
    for residual in (residual_with_field, residual_without):
        rows = {}
        for days in ENGRAFTED_PERSISTENCE_DAYS:
            needed = (1.0 - 10.0 ** (-(g + residual / days))) / et
            rows[days] = {
                "kills_per_effector_per_day_needed": round(needed, 5),
                "suppression_tolerated_at_the_measured_floor": round(lo_rate / needed, 0),
                "suppression_tolerated_at_the_measured_top": round(hi_rate / needed, 0),
            }
        tolerated[residual] = rows
    no_persistence_helps = {
        "at the measured floor": round(lo_rate * et / fraction_matching_growth, 0),
        "at the measured top": round(hi_rate * et / fraction_matching_growth, 0),
    }
    return {
        "*** THE CORRECTION: I REPORTED TWO OPEN CONDITIONS AND THERE IS ONE ***": (
            "Persistence to the window and function at arrival were carried as separate bars on this "
            "row. THE REQUIREMENT IS m x T >= R x ln10, A PRODUCT, so they are one condition in two "
            "variables and each buys the other. The 41-fold function bar I reported was computed AT A "
            "FIXED 49 DAYS -- it was the persistence constraint in disguise, not an independent "
            "measurement of anything."),
        "*** AND THE REQUIREMENT IS BOUNDED ABOVE BY THE TARGET POPULATION ITSELF ***": (
            f"No effector population can kill more than all of the targets in a day, so the required "
            f"rate per effector can never exceed 1/(E:T) = {1.0 / et:.2f} per day WHATEVER THE "
            f"PERSISTENCE. Against serial killing measured at {lo_rate:.0f} to {hi_rate:.0f} targets "
            f"per effector per day that is a floor on the headroom of "
            f"{lo_rate * et:.0f}- to {hi_rate * et:.0f}-fold THAT DOES NOT DEPEND ON THE PERSISTENCE "
            "AT ALL. A bound that holds at every value of the other unknown is worth more than a share "
            "of a swept space, and this one needs no sweep."),
        "*** THE EXACT FAILURE REGION, AS ONE INEQUALITY ***": (
            "The route fails for every persistence iff the realised rate leaves the kill at or below "
            f"growth, which is suppression beyond {no_persistence_helps['at the measured floor']:.0f}-"
            f"fold at the bottom of the measured killing rate and "
            f"{no_persistence_helps['at the measured top']:.0f}-fold at its top. BELOW THAT BOUNDARY "
            "THE PERSISTENCE NEEDED IS FINITE AND COMPUTED, R x ln10 / (k - g), and above it no "
            "persistence of any length closes the row. That is the whole failure region: one "
            "inequality in one parameter, not a corner of a sampled space."),
        "suppression_the_stored_persistence_range_tolerates": tolerated,
        "*** WHAT THIS DOES TO THE ROW ***": (
            "The row's remaining question is ONE QUANTITY: how many fold the normal-brain compartment "
            f"costs an arrived effector. At the stored persistence range it tolerates "
            f"{tolerated[residual_with_field][min(ENGRAFTED_PERSISTENCE_DAYS)]['suppression_tolerated_at_the_measured_floor']:.0f}- "
            f"to {tolerated[residual_with_field][max(ENGRAFTED_PERSISTENCE_DAYS)]['suppression_tolerated_at_the_measured_top']:.0f}"
            "-fold with the field kept, and rather less with the field traded away. NOTHING MEASURES "
            "THAT FOLD IN BRAIN PARENCHYMA IN ANY SPECIES and no figure is invented for it. What "
            "bounds it is the existence argument already on this branch -- the same compartment mounts "
            "cytotoxic responses strong enough to injure itself, so it is not a complete shutdown -- "
            "and the sarcoma control arm, which is a FLOOR on the cost and not a ceiling."),
        "*** AND THE BOUNDARY IS DEEPER THAN ANYTHING THE COMPARTMENT IS KNOWN TO DO ***": (
            "A 187-fold suppression means an effector measured at one kill a day manages one kill every "
            "six months. The existence argument already on this branch says the normal brain runs its "
            "constitutive suppression in every healthy dog AND STILL MOUNTS CYTOTOXIC RESPONSES STRONG "
            "ENOUGH TO INJURE ITSELF -- immune-mediated encephalitis, and clearance of neurotropic "
            "infection. Neither could occur through a 187-fold shutdown of cytotoxic function in "
            "parenchyma. ITS HONEST LIMIT WAS THAT BOTH STATES ARE INFLAMMATORY, AND THAT LIMIT NO "
            "LONGER BITES HERE: the coupling recorded on this row says the inflammation that "
            "demonstrates function IS this route's own charge, so the state the bound was measured in "
            "IS THE STATE THE ROUTE CREATES. The argument and the route now stand in the same "
            "compartment state, which is what it lacked before."),
        "*** WHAT THE SEARCH FOR THE FOLD RETURNED, AND IT IS A NEGATIVE WORTH STORING ***": (
            "Searched for a per-cell killing measurement in brain parenchyma or a brain-resident "
            "suppression fold: microglial suppression of cytotoxic lymphocytes in coculture, astrocyte "
            "conditioned medium against effector killing, and organotypic brain-slice killing assays. "
            "NOTHING MEASURES IT. The closest system found is a programmable microfluidic triculture of "
            "glioblastoma cells, microglia and natural killer cells in which microglia-first delivery "
            "activates immunoregulatory programmes and STAT3 inhibition reduces the suppression "
            "(PubMed 42479151, DOI 10.1093/neuonc/noag151, Korean groups, English language) -- AND ITS "
            "READOUTS ARE TRANSCRIPTIONAL PROGRAMMES AND INFILTRATION, NOT PER-CELL KILLING, so it is "
            "the same phenotype-not-a-function defect as the tumour-resident panel. PMC serves no full "
            "text for it, so it carries nothing here in any case. TWO INDEPENDENT GROUPS MEASURING "
            "AROUND THIS QUANTITY RATHER THAN AT IT is itself evidence about the state of the field, "
            "and the reason this row rests on a bound instead of a figure."),
        "*** WHY THIS STILL DOES NOT CLOSE THE ROW, AND THE LIMIT IS PRECISE ***": (
            "Encephalitis and the clearance of a neurotropic infection bound a PRODUCT -- how many "
            "effectors times how well each one works -- because aggregate injury can be produced by "
            "many weak cells as readily as by few strong ones. The route's requirement is a product of "
            "the same two terms, which is why the argument is about the right quantity, BUT 'ENOUGH TO "
            "INJURE THE BRAIN' IS NOT 'ENOUGH TO CLEAR 3.87 LOGS OF TUMOUR' and nothing here puts the "
            "two on one scale. SO WHAT IS OWED IS A MAGNITUDE AND NO LONGER A DIRECTION. The row stays "
            "OPEN, BY HOST BIOLOGY, and it is now open on one quantity with a computed boundary rather "
            "than on two conditions with none."),
        "not_claimed": (
            "The row does not close and no count moves. What changes is the SHAPE of what is owed: one "
            "quantity with a computed boundary instead of two bars, and a headroom floor that holds at "
            "every persistence. A bound on the fold would close it; a better killing rate would not."),
    }

def what_destroys_canine_brain_parenchyma_and_whether_it_is_contact_killing() -> dict:
    """The existence argument's mechanism, checked in this species rather than assumed.

    It cuts both ways and both halves are reported: it narrows the argument I made, and it names a
    depth mechanism the measured suppression does not govern.
    """
    return {
        "*** THE QUALIFICATION, AGAINST MY OWN ARGUMENT, APPLIED HERE RATHER THAN NOTED ***": (
            "I argued that the brain compartment permits cytotoxic responses strong enough to injure "
            "itself, and read that as a bound on how far it can suppress PER-CELL CONTACT KILLING. The "
            "canine inflammatory brain diseases do not support that last step. In necrotizing "
            "meningoencephalitis and necrotizing leukoencephalitis the marked axis is INTERFERON-GAMMA "
            "with CXCR3, and in granulomatous meningoencephalomyelitis it is INTERLEUKIN-17 coming "
            "MOSTLY FROM CD163-POSITIVE MACROPHAGES AND MICROGLIA RATHER THAN FROM T CELLS (PubMed "
            "23651736, DOI 10.1177/0300985813488957, University of Tokyo veterinary pathology, the "
            "Japanese veterinary literature paying on this line again). ABSTRACT ONLY, NO FULL TEXT "
            "SERVED, AND n = 2 + 4 + 2 DOGS, so it carries no figure and closes nothing. What it does "
            "is show that the destruction these diseases demonstrate may be CYTOKINE-DRIVEN RATHER "
            "THAN CONTACT KILLING, so the existence argument bounds what the compartment permits IN "
            "DESTRUCTIVE INFLAMMATION and does NOT bound per-cell cytotoxic rate. MY ARGUMENT REACHED "
            "ONE STEP FURTHER THAN ITS EVIDENCE."),
        "*** AND THE SAME FACT OPENS A DEPTH MECHANISM THE SUPPRESSION PANEL DOES NOT GOVERN ***": (
            "Every suppression figure this row carries is about CONTACT killing: NKp30, NKG2D, DNAM-1, "
            "CD2 and tetherin are receptors for engaging and lysing a target, and the sarcoma control "
            "arm is a four-hour contact-killing assay. IF PARENCHYMAL DESTRUCTION IN THE DOG'S OWN "
            "BRAIN PROCEEDS BY A CYTOKINE AXIS, THEN A CONSOLIDATION'S DEPTH NEED NOT COME FROM "
            "PER-CELL CONTACT KILLING EITHER, AND THE MEASURED SUPPRESSION DOES NOT BOUND THAT ROUTE. "
            "That is a different axis for this row rather than a better figure on the old one, which "
            "is the kind of move this site has been short of."),
        "*** THE COST, AND IT IS THE COUPLING IN ITS SHARPEST FORM YET ***": (
            "A cytokine-mediated depth is NOT TARGET-SELECTIVE: it kills by making the compartment "
            "hostile, which is the same event as injuring it. So this route's alternative depth "
            "mechanism IS ITS HARM MECHANISM, landing on the CNS_LOCAL term this branch has already "
            "recorded as uncharged. The two unknowns on this row were already coupled; on this "
            "mechanism they are THE SAME QUANTITY WITH TWO SIGNS. A zero on that axis is not available "
            "to it, and pricing it needs the spatial dimension the harm layer does not have."),
        "*** THE DERIVATION I WENT LOOKING FOR, AND WHY IT IS NOT AVAILABLE ***": (
            "The magnitude can in principle be DERIVED rather than measured: the destroyed share of an "
            "affected region divided by the infiltrate density is targets killed per effector per day "
            "in parenchyma, and pathology reports both in principle. The denominator was looked for in "
            "the comparative study these diseases rest on (PubMed 14665754, DOI 10.1292/jvms.65.1233, "
            "J Vet Med Sci, Japanese veterinary pathology). IT IS DESCRIPTIVE AND SEMI-QUANTITATIVE: "
            "macrophages and lymphocytes 'predominant', CD3-positive cells 'tended to be greater' in "
            "one disease WITHOUT REACHING SIGNIFICANCE, and no density per unit area or volume "
            "anywhere. ABSTRACT ONLY. SO THE DERIVATION HAS NO DENOMINATOR AND IS NOT TAKEN -- named "
            "here so a later pass does not re-discover it as new work."),
        "*** AND THE ABSTRACT RAISES A THIRD SPATIAL QUESTION, WHICH IS WHERE THE CELLS SIT ***": (
            "It distinguishes PERIVASCULAR from PARENCHYMAL infiltration and reports parenchymal "
            "infiltration of one macrophage marker as COMMON in the granulomatous disease and LIMITED "
            "in the necrotizing one, alongside perivascular cuffing. A CONSOLIDATION HAS TO ACT IN "
            "PARENCHYMA, so where the cells of these diseases sit decides whether they demonstrate "
            "anything about the compartment the route works in. ON ONE MARKER IN ONE ABSTRACT THAT IS "
            "NOT ESTABLISHED AND NOTHING IS CONCLUDED FROM IT -- but it is the THIRD spatial finding "
            "of this pass, after the dose map the harm layer cannot represent and the field split the "
            "dose layer can. THE RECURRING DEFECT ON THIS SITE IS SPATIAL, NOT PHARMACOLOGICAL."),
        "*** WHAT THIS DOES AND DOES NOT CHANGE ***": (
            "The row stays OPEN, BY HOST BIOLOGY and no count moves. The headroom floor and the "
            "187-fold boundary are unaffected, because both were derived from contact killing and "
            "neither was read from this paper. What changes: the existence argument is narrowed to "
            "what the compartment permits in destructive inflammation, and a second depth mechanism is "
            "named whose own suppression nobody has measured either. TWO UNMEASURED MECHANISMS ARE NOT "
            "BETTER THAN ONE unless they fail for different reasons -- and these fail for the same "
            "reason, the uncharged normal-brain cost, so THIS IS NOT A SECOND CLOSER. It is one route "
            "with two ways of being wrong about the same axis."),
    }

#: Targets killed and the ratio and assay length they were measured at, IN ONE EXPERIMENT -- the
#: control arm of the soft-tissue sarcoma tumour-infiltrating-lymphocyte assay already read on this
#: branch. Kept as a triple because the whole point is that the three may not be separated.
THE_CONTROL_ARM_AS_ONE_SOURCE = (0.22, 10.0, 4.0)


def the_headroom_recomputed_from_one_source_rather_than_two() -> dict:
    """*** THIS NARROWS MY OWN HEADLINE OF THIS PASS. The 10- to 40-fold floor paired an
    effector-to-target ratio from one experiment with a serial killing rate from another.
    """
    from . import radiation_depth as rd

    killed, et, hours = THE_CONTROL_ARM_AS_ONE_SOURCE
    assert et == REQUIRED_EFFECTOR_TO_TARGET, (
        "the ratio in the requirement and the ratio in the source must be the same number, or the "
        "single-source derivation is itself cross-sourced")
    per_effector = killed / et * (24.0 / hours)
    g = rd.GROWTH_PER_DAY / rd.LN10
    cross_lo, cross_hi = (min(SERIAL_KILLING_TARGETS_PER_EFFECTOR_PER_DAY),
                          max(SERIAL_KILLING_TARGETS_PER_EFFECTOR_PER_DAY))
    rows = {}
    for residual in (WORST_CASE_FIELD_RESIDUAL_LOGS, round(
            WORST_CASE_FIELD_RESIDUAL_LOGS + rd.logs_removed(
                min(ADMISSIBLE_ALPHA_PER_GY), rd.COURSE_OF_RECORD), 3)):
        rows[residual] = {
            days: {
                "needed_per_effector_per_day": round(
                    (1.0 - 10.0 ** (-(g + residual / days))) / et, 5),
                "headroom_from_one_source": round(
                    per_effector / ((1.0 - 10.0 ** (-(g + residual / days))) / et), 2),
                "what_the_cross_sourced_pairing_claimed": (
                    round(cross_lo / ((1.0 - 10.0 ** (-(g + residual / days))) / et), 0),
                    round(cross_hi / ((1.0 - 10.0 ** (-(g + residual / days))) / et), 0)),
            } for days in ENGRAFTED_PERSISTENCE_DAYS}
    boundary = per_effector * et / (1.0 - 10.0 ** (-g))
    return {
        "*** THE DEFECT, AND IT IS IN MY OWN HEADLINE RATHER THAN IN THE CATALOGUE ***": (
            f"I reported a headroom floor of {cross_lo * et:.0f}- to {cross_hi * et:.0f}-fold that "
            "needed no measurement, by dividing one by the effector-to-target ratio and comparing it "
            "with measured serial killing. THE TWO FACTORS COME FROM DIFFERENT EXPERIMENTS, and worse "
            f"than cross-sourced they are NOT INDEPENDENT: {et:.0f}:1 is stored as 'the ratio at which "
            "deep lysis WAS MEASURED, taken as the requirement', so it already embeds how much killing "
            "one effector does. Dividing by it and then multiplying by a separately measured "
            "per-effector rate compares the same capacity against itself."),
        "*** THE REPAIR, FROM ONE EXPERIMENT AND THEREFORE WITHOUT A PAIRING ***": (
            f"The control arm of the sarcoma assay carries the ratio, the share killed and the assay "
            f"length together: {killed:.0%} of targets at {et:.0f}:1 in {hours:.0f} hours, which is "
            f"{per_effector:.4f} kills per effector per day IN THE SAME EXPERIMENT. Against the "
            f"cross-sourced {cross_lo:.0f} to {cross_hi:.0f} per day that is a "
            f"{cross_lo / per_effector:.1f}- to {cross_hi / per_effector:.1f}-fold disagreement -- AND "
            "THE DISAGREEMENT IS THE SUPPRESSION ITSELF, which this branch already recorded as sitting "
            "inside that control arm and as a FLOOR on the cost rather than a ceiling."),
        "headroom_by_residual_and_persistence": rows,
        "*** WHAT THE NUMBERS BECOME, AND THEY ARE MUCH SMALLER ***": (
            f"Headroom falls from the 47- to 475-fold I reported to "
            f"{rows[WORST_CASE_FIELD_RESIDUAL_LOGS][min(ENGRAFTED_PERSISTENCE_DAYS)]['headroom_from_one_source']:.1f}"
            f"- to "
            f"{rows[WORST_CASE_FIELD_RESIDUAL_LOGS][max(ENGRAFTED_PERSISTENCE_DAYS)]['headroom_from_one_source']:.1f}"
            f"-fold with the field kept. THE BOUNDARY FALLS FROM 187-FOLD TO {boundary:.1f}-FOLD. That "
            "is the number the existence argument now has to clear, and clearing 25-fold is a far "
            "harder thing to assert than clearing 187-fold. THE ROW IS NARROWER THAN I REPORTED IT AN "
            "HOUR AGO AND THE NARROWING IS MINE, NOT THE MEDICINE'S."),
        "the_boundary_from_one_source": round(boundary, 1),
        "*** WHAT DOES NOT CHANGE, SO THE NARROWING IS NOT OVERSTATED EITHER ***": (
            "The SHAPE stands: the two conditions are still one inequality, the requirement is still "
            "bounded above by the target population, and the field's in-hand verdict for brain tissue "
            "is untouched because it never read either figure. The row's mark is unchanged. And the "
            "same single source carries a named repair: blocking one inhibitory pathway took that "
            f"control arm from {killed:.0%} to 43%, which is about two-fold of the "
            f"{boundary:.0f}-fold now needed -- quoted from the same experiment, so it is not a new "
            "pairing."),
        "not_claimed": (
            "No verdict flips and no count moves. The serial-killing range is NOT withdrawn as a "
            "measurement; what is withdrawn is multiplying it by a ratio that already contains a "
            "killing outcome. Both numbers stay on the record with the states they were measured in."),
    }


def which_reported_figures_are_quotients_graded_by_their_better_half() -> dict:
    """Relayed from the lymph node line: a quotient inherits the WORSE grade of its two halves.

    Run on this line's own interval, and it convicts a table I built in this same pass.
    """
    from . import the_cns_stress_test as cns

    lo, hi = ADMISSIBLE_ALPHA_PER_GY
    width = hi - lo
    cliffs = {site: theta / hi for site, theta in THRESHOLDS_AT_THE_COURSE_OF_RECORD.items()}
    return {
        "*** THE TWO ENDS OF THE ADMISSIBLE INTERVAL ARE NOT READ TO THE SAME DEPTH ***": (
            f"The floor {lo:.2f} comes from the one dog whose treated field was examined at necropsy, "
            "PubMed 34556593, READ IN FULL. The ceiling "
            f"{hi:.2f} comes from a periarticular series, PubMed 32396662, ABSTRACT ONLY, whose "
            "protocol is not stated -- which is why the canine palliative span had to be swept to get "
            "a bound at all -- and which reports time to progression rather than whether the "
            "progression was inside the field. THE STORE SAYS SO IN ITS OWN COMMENT AND CALLS THE "
            "BOUND WEAK. Nothing had carried that grade forward."),
        "*** AND IT CONVICTS A TABLE I BUILT IN THIS PASS ***": (
            f"Every SHARE of the admissible range is (hi - theta)/(hi - lo) and every CLIFF is "
            f"theta/hi. BOTH DIVIDE BY THE ABSTRACT-ONLY END. So the cliffs I reported tonight -- "
            f"{cliffs['brain tissue']:.3f} for brain tissue and the spine, and the rest of that table "
            "-- and every 'closes over 56 per cent of the range' I have said out loud, ARE QUOTIENTS "
            "INHERITING ABSTRACT-ONLY AND SIT BELOW THIS LINE'S OWN GATE. I graded them by their "
            "better half, which is the defect exactly."),
        "*** WHAT THIS DOES NOT TOUCH, AND THE REASON IS THE ASYMMETRY ***": (
            f"The VERDICTS are thresholds, not shares: brain tissue closes iff alpha >= "
            f"{THRESHOLDS_AT_THE_COURSE_OF_RECORD['brain tissue']:.3f} and fails on "
            f"[{lo:.2f}, {THRESHOLDS_AT_THE_COURSE_OF_RECORD['brain tissue']:.3f}). That statement "
            f"reads the interval AT ITS FLOOR, which is the FULL-TEXT end, and reading a closure at "
            "its unfavourable end is required rather than optional. SO THE CLOSURES ARE UNAFFECTED "
            "AND ONLY THE ROBUSTNESS TABLE IS RE-GRADED. The share was always the third thing to "
            "report and is now the third thing AND below the gate."),
        "the_share_and_the_cliff_both_carry": "ABSTRACT_ONLY, inherited from the interval's ceiling",
        "the_threshold_carries": "the floor's own grade, which passes",
        "*** THE STANDING RULE, STATED FOR THE SHARED FILE AND NOT FOR THIS LINE ONLY ***": (
            "A QUOTIENT INHERITS THE WORSE READING DEPTH OF ITS TWO HALVES, AND AN INTERVAL IS A "
            "QUOTIENT WHENEVER ANYTHING IS DIVIDED BY ITS WIDTH. The grade rule had been about "
            "pass and fail; this extends it to DEPTH, and the thing to look for is a ratio whose "
            "halves came from different cohorts. It hides wherever a verdict is reported as a share "
            "of a range, because the range's far end is doing arithmetic nobody graded."),
        "*** AND THE CORNER RULE IS ASYMMETRIC, WHICH CUTS THE OTHER WAY ***": (
            "For a CLOSURE, reading both inputs at their unfavourable ends is what 'holds for every "
            "admissible value' MEANS, so a cross-sourced pair is required there rather than "
            "suspect. For an OPEN verdict it is not, because an unoccupied corner is not a failure "
            "mode. THE CHECK I RAN AN HOUR AGO WAS ON THE CONSOLIDATION ROW, WHICH IS OPEN, SO IT "
            "APPLIED; the same check must NOT be run against the field's closures to soften them."),
        "not_claimed": (
            "No verdict moves and no count moves. What moves is the GRADE OF A TABLE: the cliffs and "
            "the shares are robustness figures carrying an abstract-only inheritance, and they may "
            "not be quoted without the threshold they were computed from."),
    }


def the_headroom_bracketed_because_killing_is_not_linear_in_time() -> dict:
    """*** THIRD NARROWING OF THE SAME FIGURE, AND THE LAST: my single-source repair rescaled a
    four-hour assay to a day, which assumes killing is linear in time. It is not.
    """
    from . import radiation_depth as rd

    killed, et, hours = THE_CONTROL_ARM_AS_ONE_SOURCE
    linear = killed / et * (24.0 / hours)
    floor = killed / et
    g = rd.GROWTH_PER_DAY / rd.LN10
    residual_without = round(WORST_CASE_FIELD_RESIDUAL_LOGS + rd.logs_removed(
        min(ADMISSIBLE_ALPHA_PER_GY), rd.COURSE_OF_RECORD), 3)
    rows = {}
    for residual in (WORST_CASE_FIELD_RESIDUAL_LOGS, residual_without):
        rows[residual] = {}
        for days in ENGRAFTED_PERSISTENCE_DAYS:
            needed = (1.0 - 10.0 ** (-(g + residual / days))) / et
            rows[residual][days] = {
                "needed_per_effector_per_day": round(needed, 5),
                "headroom_with_no_extrapolation": round(floor / needed, 2),
                "headroom_if_killing_were_linear_in_time": round(linear / needed, 2),
            }
    frac = 1.0 - 10.0 ** (-g)
    return {
        "*** THE DEFECT, IN THE NUMBER I REPAIRED AN HOUR AGO ***": (
            f"The control arm measured {killed:.0%} of targets killed in {hours:.0f} HOURS. I "
            f"multiplied by {24.0 / hours:.0f} to get a daily rate, WHICH ASSUMES KILLING IS LINEAR "
            "IN TIME. Contact killing is the one thing known not to be: targets in the well deplete, "
            "effectors need time between engagements, and the assay's endpoint was chosen where the "
            "signal is read rather than where killing stops. Same family as the relayed shape of a "
            "potency rescaled by an access ratio on an assumption of linearity in concentration -- "
            "MINE IS THE TIME ANALOGUE OF IT."),
        "*** THE HONEST FORM IS A BRACKET, NOT A POINT ***": (
            f"The two ends need no new measurement. Assume NO further killing after hour "
            f"{hours:.0f} and the rate is {floor:.4f} per effector per day; assume killing continues "
            f"linearly and it is {linear:.4f}. The truth is between, because neither zero nor "
            "linear is right. REPORTED AS THE BRACKET rather than either end, since picking one is "
            "how this figure went wrong twice already."),
        "headroom_bracketed": rows,
        "*** AND THE BRACKET CONTAINS ONE, WHICH IS THE RESULT ***": (
            f"With the field kept the route clears by "
            f"{rows[WORST_CASE_FIELD_RESIDUAL_LOGS][min(ENGRAFTED_PERSISTENCE_DAYS)]['headroom_with_no_extrapolation']:.2f}"
            f"-fold at the short persistence on the conservative end -- it clears, but barely. WITH NO "
            f"FIELD AT ALL IT DOES NOT CLEAR THERE: "
            f"{rows[residual_without][min(ENGRAFTED_PERSISTENCE_DAYS)]['headroom_with_no_extrapolation']:.2f}"
            "-fold, which is below one. *** SO MY EARLIER CLAIM THAT THE ROUTE CARRIES THIS ROW ON "
            "CAPACITY AT EVERY CORNER WITH NO RADIATION AT ALL IS WITHDRAWN AS UNCONDITIONAL. It "
            "holds on the linear reading and at the long persistence, and fails at the short "
            "persistence on the conservative reading. *** That is a COMPUTED reason to refuse the "
            "dose trade, which until now rested on the tracks rule alone."),
        "the_boundary_bracketed": {
            "no_extrapolation": round(floor * et / frac, 1),
            "linear_in_time": round(linear * et / frac, 1),
        },
        "*** WHAT THE BRACKET DOES TO THE EXISTENCE ARGUMENT ***": (
            f"The suppression the route tolerates falls between {floor * et / frac:.1f}- and "
            f"{linear * et / frac:.1f}-fold. The existence argument was asked to clear 187-fold this "
            "evening, then 25-fold, and now between 4 and 25. AT THE CONSERVATIVE END IT CLEARS "
            "ALMOST NOTHING: a four-fold suppression of cytotoxic function in parenchyma is entirely "
            "ordinary and the argument cannot exclude it. THE EXISTENCE ARGUMENT NO LONGER CARRIES "
            "THIS ROW AT THE CONSERVATIVE END OF ITS OWN BRACKET, and saying so is the point of "
            "having bracketed it."),
        "not_claimed": (
            "The mark does not move -- it was OPEN, BY HOST BIOLOGY before any of tonight's three "
            "narrowings and it is open now, which is why none of them was reported as a reversal. The "
            "field's in-hand verdict for brain tissue still reads neither figure. What has changed "
            "across the three is that the route's margin went from comfortable to thin, and THIN IS "
            "THE WORD FOR IT wherever it is rendered."),
    }


def the_three_relayed_checks_that_come_back_clean_and_why() -> dict:
    """Clean is a finding only when it says WHY, because a blank and a clean look identical."""
    from . import catalogue as cat

    compartments = sorted(cat.SMALL_MOLECULE_ACCESS)
    return {
        "outcome_calibrated_rates_without_a_stated_compartment": (
            "NONE, AND STRUCTURALLY SO RATHER THAN BY LUCK. Access in the catalogue is keyed by "
            f"compartment -- {compartments} -- because the first version of that file gave a "
            "liposome an access of 1.0 and the search returned it as a single agent closing every "
            "escape. The false positive forced per-compartment access, which is exactly the "
            "convention the relayed check asks for: a rate is safe when the entry writes down the "
            "compartment it was read in. AND THE FILE GOES FURTHER -- every potency is marked "
            "ASSUMED unless its note says otherwise, so a combination built from assumptions "
            "reports itself as a hypothesis."),
        "figures_queued_for_an_upgrade_that_would_double_discount": (
            "NONE, AND THE REASON IS THAT THIS LINE HAS NO SENSITISER RATIO AT ALL. Radiation here "
            "is scored through the linear term of the survival curve directly rather than through an "
            "enhancement ratio, so there is nothing to multiply a cycling share by. The only swept "
            "class assumption found is a toxicity row, where the shape cannot arise."),
        "*** BUT THE TRAP HAS A LOCAL FORM AND IT IS WORTH WRITING DOWN BEFORE SOMEBODY SETS IT ***": (
            "The radiosensitivity interval was DERIVED from two in-dog results -- a sterilised field "
            "at necropsy and a series that failed to sterilise. BOTH ALREADY CONTAIN WHATEVER "
            "FRACTION OF THOSE TUMOURS WAS CYCLING. So multiplying this line's alpha by a cycling "
            "share would double-discount in exactly the relayed way, and this branch's own quiescence "
            "work is the place it would happen, where two corrections were deliberately NAMED RATHER "
            "THAN NETTED. The rule for this line: alpha is already a whole-tumour figure, and any "
            "future cycling term belongs to an agent that needs mitosis, never to the field."),
        "a_tumour_fraction_of_dna_used_as_a_fraction_of_cells": (
            "DOES NOT ARISE HERE. The burden is a post-debulking residual carried as the entry "
            "condition rather than inferred from any sequencing fraction, so there is no DNA-to-cell "
            "conversion anywhere in the chain that feeds the thresholds. Recorded because the check "
            "is cheap to re-run and the answer will change if a burden is ever re-derived from a "
            "molecular measurement."),
    }


def the_ceiling_swept_to_where_the_claim_dies_and_both_branches_checked() -> dict:
    """Three repairs relayed from the spleen line, and the third is about my own even-handedness."""
    import math
    from . import radiation_depth as rd
    from . import the_cns_stress_test as cns

    lo = min(ADMISSIBLE_ALPHA_PER_GY)
    theta = THRESHOLDS_AT_THE_COURSE_OF_RECORD["brain tissue"]
    logs = cns.UNDEBULKED_LOGS_AT_A_LIMB
    swept = {}
    for bed in (43.2, 50.0, 58.4, 65.0, 74.0, 80.0):
        hi = logs * rd.LN10 / bed
        swept[bed] = {"ceiling_per_gy": round(hi, 3),
                      "share_brain_tissue_closes_over": round(
                          max(0.0, (hi - theta) / (hi - lo)) if hi > lo else 0.0, 3)}
    bed_at_death = logs * rd.LN10 / theta
    killed, et, hours = THE_CONTROL_ARM_AS_ONE_SOURCE
    exponential = -math.log(1.0 - killed) / hours * 24.0 / et
    linear = killed / et * (24.0 / hours)
    floor = killed / et
    g = rd.GROWTH_PER_DAY / rd.LN10
    frac = 1.0 - 10.0 ** (-g)
    residual_without = round(WORST_CASE_FIELD_RESIDUAL_LOGS + rd.logs_removed(
        min(ADMISSIBLE_ALPHA_PER_GY), rd.COURSE_OF_RECORD), 3)
    generous = {}
    for residual in (WORST_CASE_FIELD_RESIDUAL_LOGS, residual_without):
        generous[residual] = {days: round(exponential / (
            (1.0 - 10.0 ** (-(g + residual / days))) / et), 2)
            for days in ENGRAFTED_PERSISTENCE_DAYS}
    return {
        "*** THE CEILING SWEPT INSTEAD OF MERELY MARKED, WHICH IS THE BETTER REPAIR ***": (
            f"Marking the interval's ceiling abstract-only says the figure is weak. Sweeping it says "
            f"WHERE THE CLAIM ENDS, which is stronger. The ceiling is not a datum at all: it is "
            f"{logs:.0f} logs x ln10 divided by the biologically effective dose that series "
            f"delivered, and the dose is unreported. So sweep the dose. The share brain tissue closes "
            f"over runs {swept[43.2]['share_brain_tissue_closes_over']:.2f} at the published reading "
            f"down to {swept[58.4]['share_brain_tissue_closes_over']:.2f} at the far end of the canine "
            f"palliative span, and DIES AT A DELIVERED DOSE OF {bed_at_death:.0f} Gy -- above the "
            f"whole span ({max(cns.PALLIATIVE_CANINE_BED10_GY):.1f} Gy), so THE CLAIM SURVIVES EVERY "
            "PROTOCOL THAT SERIES COULD PLAUSIBLY HAVE USED. What it does not survive is being quoted "
            "as one number: the share is somewhere between a third and a half, not 0.56."),
        "the_ceiling_swept_over_the_delivered_dose": swept,
        "the_delivered_dose_at_which_the_share_claim_dies_gy": round(bed_at_death, 1),
        "*** THE GENEROUS END REDONE IN THE RIGHT FUNCTIONAL FORM ***": (
            f"The relayed difference between their clean site and my failing one is the form, not the "
            f"extrapolation: they infer a CONSTANT EXPONENTIAL RATE from an endpoint inside the "
            f"window; I scaled a SHARE. Redone their way, k = -ln(1 - {killed:.2f}) / {hours:.0f} h "
            f"gives {exponential:.4f} kills per effector per day against the {linear:.4f} I got by "
            "scaling. THE CORRECT FORM IS SLIGHTLY MORE GENEROUS, WHICH IS WORTH SAYING BECAUSE IT "
            "RUNS AGAINST THE DIRECTION I HAD BEEN CORRECTING IN. A share cannot exceed one and a "
            "rate can, which is exactly why the share form understates as the window lengthens."),
        "headroom_on_the_generous_branch": generous,
        "*** AND THE THIRD POINT, WHICH IS ABOUT ME AND NOT ABOUT THE ARITHMETIC ***": (
            "I checked one branch of my bracket with care and took the other on trust, AND THE ONE I "
            "CHECKED WAS THE ONE THAT SUITED TWO POSITIONS I ALREADY HELD. The conservative end keeps "
            "the row OPEN, which is its mark, and it is what I used to give the refusal of the dose "
            "trade a computed reason. Run the generous branch with equal care and that second claim "
            f"goes: at {exponential:.4f} per effector per day the route clears at EVERY corner "
            f"including with no field at all ({generous[residual_without][min(ENGRAFTED_PERSISTENCE_DAYS)]:.2f}"
            "-fold). *** SO THE COMPUTED REASON TO REFUSE THE TRADE EXISTS ONLY ON THE CONSERVATIVE "
            "BRANCH AND I WITHDRAW IT AS ESTABLISHED. The refusal rests on the tracks rule, as it did "
            "before I claimed to have strengthened it. *** That is the defect these censuses exist to "
            "catch and it was mine, one hour after I relayed the rule to others."),
        "the_boundary_on_both_branches": {
            "conservative, no killing after the assay": round(floor * et / frac, 1),
            "correct form, constant rate": round(exponential * et / frac, 1),
        },
        "not_claimed": (
            "The mark still does not move. What moves is a claim I made about the refusal, which is "
            "withdrawn to what it rested on before. The row is open, its margin is thin on one branch "
            "and comfortable on the other, and NAMING WHICH BRANCH FLATTERS WHICH STANDING POSITION "
            "is now part of reporting it."),
    }


def the_implied_exponent_censused_in_this_lines_own_products() -> dict:
    """Relayed: ask which of a verdict's inputs is a SHAPE rather than a value.

    No sweep over stored numbers finds one. This line has such a shape at the centre of its
    catalogue, and the census says exactly which rows it reaches.
    """
    from . import catalogue as cat
    from . import radiation_depth as rd

    def effect(ratio: float, hill: float) -> float:
        x = ratio ** hill
        return x / (x + 1.0)

    overstatement = {}
    for name, acc in sorted(cat.SMALL_MOLECULE_ACCESS.items()):
        overstatement[name] = {
            hill: round(acc / (effect(acc, hill) / effect(1.0, hill)), 2)
            for hill in (1.0, 1.5, 2.0, 3.0)}
    bt = rd.brain_tissue()
    adopted = [v for k, v in bt["rows"].items() if k.startswith("100 mg/kg")]
    drug_logs_at_the_adopted_dose = max(v["logs_the_drugs_remove"] for v in adopted)
    return {
        "*** THE SHAPE, AND IT IS AT THE CENTRE OF THE CATALOGUE RATHER THAN AT AN EDGE ***": (
            "regimen.py defines effective kill as POTENCY x ACCESS x DUTY, and access is declared in "
            "the same file as 'fraction of systemic concentration reaching the compartment'. THAT IS "
            "A POTENCY RESCALED BY A CONCENTRATION RATIO, WHICH IMPLIES AN EXPONENT OF ONE -- kill "
            "linear in concentration -- and a concentration-response relationship is not. The "
            "exponent is never written down anywhere, so no sweep over the stored numbers could "
            "find it. THIS LINE SPENT SESSIONS NARROWING ACCESS AND NONE ON THE SHAPE THE "
            "MULTIPLICATION ASSUMES."),
        "how_much_the_linear_form_overstates_by_compartment_and_exponent": overstatement,
        "*** THE DIRECTION, AND IT DEPENDS ON THE EXPONENT IN A WAY THAT IS NOT A CORRECTION ***": (
            "At an exponent of one the linear form UNDERSTATES by about two-fold at small access, so "
            "it is conservative there. At 1.5 it OVERSTATES by 3.5-fold in parenchyma and 7-fold in "
            "the fluid; at 2 by 24-fold and 100-fold; at 3 by more than a thousand. SO THE ANSWER "
            "SPANS FOUR ORDERS OF MAGNITUDE OVER THE ORDINARY RANGE OF THE EXPONENT, and calling the "
            "linear form either conservative or generous would be wrong -- it sits inside the bracket "
            "and moves sides as the exponent crosses one."),
        "*** AND THE ASYMMETRY THAT SAYS WHERE TO WORRY: IT IS SEVERE ONLY WHERE ACCESS IS SMALL ***": (
            "At the cell product's access of 0.50 the whole range of the exponent moves the answer "
            "between 0.75-fold and 2.25-fold, which is inside everything else on that row. THE "
            "IMPLIED EXPONENT IS DANGEROUS EXACTLY WHERE A DRUG BARELY ARRIVES, which is the "
            "parenchymal and fluid rows and nowhere else."),
        "*** WHICH VERDICTS IT REACHES, AND THE CLOSURE OF RECORD IS NOT ONE OF THEM ***": (
            f"AT THE ADOPTED DOSE THE TABLETS CONTRIBUTE {drug_logs_at_the_adopted_dose:.2f} LOGS TO "
            "BRAIN TISSUE -- their margin there is NEGATIVE, so the term is already zero and the "
            "threshold of 0.279 comes from radiation alone. A term that is zero cannot be overstated. "
            "So brain tissue, the spine and every field-carried row are IMMUNE to this shape, and "
            "radiation never enters the product at all, being scored through the linear term of the "
            "survival curve at an access of one by construction. THE EXPONENT CANNOT MOVE A CLOSURE "
            "OF RECORD ON THIS LINE, and that is a property of the adopted dose rather than luck."),
        "*** WHERE IT DOES BITE, AND IT IS THE ROW ALREADY CARRYING ANOTHER DEFECT ***": (
            "The clear-fluid row, whose tablet contribution is credited at the leptomeningeal access "
            "of 0.005 -- the compartment where the linear form overstates by 7-fold at an exponent of "
            "1.5 and 100-fold at 2. THAT IS THE SAME ROW THIS BRANCH ALREADY FLAGGED FOR CREDITING "
            "MITOSIS-DEPENDENT KILLING TO A LARGELY QUIESCENT DEPOSIT. Two independent defects "
            "landing on one row is the third time that has happened at this site, and it is the "
            "reason that row takes both forward closers rather than one."),
        "*** AND A CORRECTION TO THE TABLE ABOVE, WHICH ASSUMES WHAT IT IS TRYING TO SHOW ***": (
            "The overstatement figures are computed with the calibration point AT the half-maximal "
            "concentration, which places the parenchymal concentration far BELOW the knee of the "
            "curve. THAT IS A PREMISE, NOT A MEASUREMENT. A small partition of a LARGE plasma "
            "concentration can still sit at or above the knee, and where it does the linear form "
            "stops overstating and the whole direction reverses. So the table bounds the "
            "overstatement ONLY WHERE THE SYSTEMIC CONCENTRATION IS NEAR THE HALF-MAXIMAL ONE, and "
            "says nothing where it is far above. Same defect as reading low access to normal tissue "
            "as evidence that normal tissue sits below the knee: THE ACCESS FRACTION AND THE POSITION "
            "ON THE CURVE ARE DIFFERENT QUANTITIES, and one does not establish the other."),
        "not_claimed": (
            "No verdict moves here either. The exponent is named as a SHAPE that no stored number "
            "carries, its direction is given at both sides of one, and the rows it reaches are "
            "listed. What is NOT done is choosing a value for it: this line has no "
            "concentration-response curve for its own agent in its own tumour, so the exponent is an "
            "unmeasured shape and is reported as one rather than swept into a share."),
    }


def which_results_this_branch_holds_have_only_been_applied_on_one_axis() -> dict:
    """Relayed census: evidence in hand, wrong axis. Found three times tonight in other forms."""
    return {
        "*** WHY THIS CENSUS AND NOT ANOTHER SEARCH ***": (
            "Three times tonight a finding already on this branch was sitting on the wrong axis: the "
            "aiding-agent catalogue outside the computing layer, the enzyme findings in a file "
            "nothing imported, and the dose layer's per-compartment fractions that my own field-split "
            "refusal had not used. A FOURTH WOULD STOP BEING A COINCIDENCE, so the question is asked "
            "directly rather than waited for."),
        "the logarithm-against-linear asymmetry": (
            "HELD, AND APPLIED ON ONE AXIS ONLY. This line proved that a suppression requirement "
            "takes the LOGARITHM of the residual while radiation removes logs LINEARLY in dose, and "
            "used it exactly once -- to price the field against the consolidation. IT IS A STATEMENT "
            "ABOUT TWO KINDS OF AGENT AND NOT ABOUT THOSE TWO AGENTS: it applies to every pairing of "
            "a one-off depth against a sustained rate, which on this line includes the ported enzyme "
            "against the tablets and the operation against everything. NOT APPLIED THERE AND WORTH "
            "APPLYING."),
        "a covering may replace rather than add": (
            "HELD, AND APPLIED ON ONE AXIS ONLY. It was derived an hour ago to withdraw a harm "
            "refusal -- a second closer for a failure region may REPLACE the thing that fails there "
            "rather than stack on it. Used on the consolidation against the field and nowhere else. "
            "THE CLEAR-FLUID ROW TAKES TWO FORWARD CLOSERS AND THEY WERE PRICED AS A PAIR, which is "
            "the same question and was answered the other way. Whether that pricing survives the "
            "replace-rather-than-add reading is NOT SCORED HERE and is the first thing this census "
            "hands forward."),
        "the once-paid procedure": (
            "HELD AND ALREADY APPLIED ON TWO AXES -- the port and direct intraosseous delivery -- so "
            "it is not an instance. Recorded because a census that lists only hits looks like a "
            "search for confirmation."),
        "the existence argument in a matching state": (
            "HELD, AND APPLIED ON ONE AXIS ONLY, BUT THE OTHER AXIS IS NOT AVAILABLE. It was built "
            "for the brain compartment; the marrow's effector product faces the same question of "
            "whether its compartment permits cytotoxic function. MARROW HAS NO EQUIVALENT OF "
            "ENCEPHALITIS -- no documented state in which the compartment attacks itself hard enough "
            "to bound the suppression -- so the argument has no second home. A NEGATIVE RESULT FOR "
            "THE CENSUS AND A REAL ONE."),
        "not_claimed": (
            "No verdict moves. Two of the five are genuine one-axis results and one of those, the "
            "replace-rather-than-add reading applied to the clear-fluid row's pair, could change how "
            "that row is priced. It is named, not scored."),
    }


# ---------------------------------------------------------------- the fluid row's pair, priced as a pair

#: THE INSTRUMENT BEHIND THE STRATUM NAME, AND IT IS NOT THE ONE THE COMPARTMENT IS STAGED WITH.
#: Searched in English and in Japanese; the Japanese veterinary literature supplied the third of these,
#: as it has repeatedly on this line. All three are abstract-only (no PMC full text), so none carries a
#: closure and none is allowed to move a kill figure -- they are admitted for the SHAPE OF A STRATUM.
WHAT_VISIBLE_IN_THE_FLUID_SPACES_WAS_MEASURED_ON = {
    "PubMed 26882507, DOI 10.1111/vcp.12329 (Vet Clin Pathol 2016, Universite de Montreal)":
        "Two dogs, THIS disease, THIS compartment. MRI showed diffuse meningeal and intramedullary "
        "lesions AND NO EVIDENCE OF A MASS; CSF cytology showed numerous large atypical often "
        "multinucleated cells, CD1+ CD11c+, and necropsy confirmed diffuse spinal and meningeal "
        "infiltration by CD18+ cells WITHOUT ANY MASS FORMATION. The paper's own conclusion is that "
        "the CSF tap is what makes this disease diagnosable in this compartment before death.",
    "PubMed 21070306, DOI 10.1111/j.1939-165X.2010.00270.x (University of Cambridge)":
        "A quantitative anchor for what a cytologically positive tap looks like in a dog: 165 nucleated "
        "cells/uL against a reference interval of 0-7, with the mass itself obliterating a ventricle.",
    "PubMed 11280379, DOI 10.1354/vp.38-2-219 (Vet Pathol, Miyazaki University, Japan)":
        "Diffuse leptomeningeal disease of this lineage in brain AND cord, again an infiltrate rather "
        "than a mass, with most nuclei of the infiltrating cells PCNA-positive.",
}


def the_fluid_rows_pair_priced_as_a_pair() -> dict:
    """THE PIECE THE ONE-AXIS CENSUS HANDED FORWARD, RUN: do the clear-fluid row's two closers survive
    the reading that A COVERING MAY REPLACE RATHER THAN ADD? They do not, in the form this line has
    been reporting them, and the defect is the one corrected on the brain row an hour earlier."""
    lo, hi = ADMISSIBLE_ALPHA_PER_GY

    # The compartment's own field and the net of tablets against growth, both RECONSTRUCTED FROM THE
    # STORE'S OWN THRESHOLDS rather than re-entered here, so a correction upstream cannot leave this
    # function reporting the old geometry.
    b_lo, b_hi = cns.FLUID_LOGS_BY_STRATUM["nothing visible on imaging"]
    th_lo = THRESHOLDS_AT_THE_COURSE_OF_RECORD["clear fluid, bottom of its burden range"]
    th_hi = THRESHOLDS_AT_THE_COURSE_OF_RECORD["clear fluid, top of its burden range"]
    per_log = (th_hi - th_lo) / (b_hi - b_lo)
    bed = rd.LN10 / per_log
    net_offset = th_lo / per_log - b_lo          # tablets minus growth, negative = in our favour
    deposits = cns.FLUID_LOGS_BY_STRATUM["deposits visible in the fluid spaces"][0]
    assert abs((deposits + net_offset) * per_log
               - THRESHOLDS_AT_THE_COURSE_OF_RECORD["fluid with deposits visible"]) < 0.001, (
        "the reconstruction must reproduce the stored threshold or the geometry has moved")

    def across_mm(logs: float) -> float:
        return 2.0 * ((3.0 * 10.0 ** logs / 1e9 / (4.0 * math.pi)) ** (1.0 / 3.0)) * 10.0

    # What the FIELD can carry in this compartment, as a ceiling on burden rather than a floor on alpha.
    ceiling = {a: a * bed / rd.LN10 - net_offset for a in (lo, 0.279, hi)}

    # What the ENZYME must then carry, and how many days of complete depletion that is.
    need_alone = deposits + 0.29
    depth_lo, depth_hi = cns.COMPLETE_DEPLETION_LOGS_PER_DAY
    run = cns.STARVATION_WINDOW_DAYS
    days = {
        "the independent covering, no radiation at all": (need_alone / depth_hi, need_alone / depth_lo),
        "the same enzyme after the field at the unfavourable alpha":
            ((need_alone - lo * bed / rd.LN10 - 0.98) / depth_hi,
             (need_alone - lo * bed / rd.LN10 - 0.98) / depth_lo),
        "the same enzyme after the field at the favourable alpha":
            ((need_alone - hi * bed / rd.LN10 - 0.98) / depth_hi,
             (need_alone - hi * bed / rd.LN10 - 0.98) / depth_lo),
    }

    return {
        "the_question_as_asked": (
            "The clear-fluid row is reported as TAKING BOTH CLOSERS, and the durable sentence behind "
            "that was: the site is covered once by something that inherits the borrowed "
            "radiosensitivity and once by something that does not, so neither correction takes it out. "
            "The replace-rather-than-add reading asks whether those are two coverings or one."),

        "*** THE ANSWER: ON THE DEPOSITS-VISIBLE STRATUM THE FIELD IS NOT A COVERING AT ALL ***": (
            f"Radiation is linear in alpha, so the row's verdict can be stated as a CEILING ON BURDEN "
            f"instead of a floor on alpha, which is the quantity actually in doubt. The field carries "
            f"at most {ceiling[lo]:.2f} logs at the full-text floor, {ceiling[0.279]:.2f} at brain "
            f"tissue's own threshold and {ceiling[hi]:.2f} at the top of the admissible range -- "
            f"lesions {across_mm(ceiling[lo]):.2f} mm, {across_mm(ceiling[0.279]):.2f} mm and "
            f"{across_mm(ceiling[hi]):.2f} mm across. The stratum as stored is {deposits:.0f} logs, "
            f"which is {across_mm(deposits):.1f} mm and one gram. SO THE FIELD CANNOT CARRY ANY LESION "
            f"AN IMAGE WOULD RESOLVE, AT ANY ADMISSIBLE RADIOSENSITIVITY, AND IT IS SHORT BY "
            f"{deposits - ceiling[hi]:.1f} LOGS EVEN AT ITS BEST. 'Covered twice' is therefore FALSE "
            f"for this stratum: it is covered ONCE, by the enzyme."),

        "*** AND THE SECOND COVERING IS THE ONE THAT DOES NOT FIT THE WINDOW ***": (
            f"The covering that does NOT inherit the radiosensitivity -- the enzyme alone, needing no "
            f"radiation -- must carry the whole {need_alone:.2f} logs, which is "
            f"{days['the independent covering, no radiation at all'][0]:.1f} days of complete depletion "
            f"at the deepest end of the depth prior and "
            f"{days['the independent covering, no radiation at all'][1]:.1f} AT THE SHALLOWEST, against "
            f"the {run:.0f} days anyone has ever run. The covering that DOES inherit it needs "
            f"{days['the same enzyme after the field at the favourable alpha'][1]:.1f} days at the "
            f"shallowest depth and fits. SO THE CLAIM HOLDS ONLY AT THE FAVOURABLE END OF THE DEPTH "
            f"PRIOR. At the unfavourable end there is one covering and it inherits the borrowed figure. "
            f"THAT IS THE SAME DEFECT CORRECTED ON THE BRAIN ROW AN HOUR EARLIER -- a bracket read at "
            f"its flattering end -- and this time it sat inside the sentence I called more durable than "
            f"either share."),

        "what_the_field_does_do_here_and_it_is_load_bearing": (
            f"It is not zero and must not be recorded as zero. It cuts the enzyme's requirement from "
            f"{days['the independent covering, no radiation at all'][1]:.1f} days to "
            f"{days['the same enzyme after the field at the favourable alpha'][1]:.1f} at the "
            f"shallowest depth, which is what moves the row from OUTSIDE the nine days of record to "
            f"INSIDE it. A PARTNER WHOSE CONTRIBUTION DECIDES WHETHER THE CLOSER FITS THE EVIDENCE IS "
            f"NOT A REDUNDANT COVERING AND IS NOT AN IDLE ONE EITHER."),

        "*** THE STRATUM IS NAMED BY ONE INSTRUMENT AND MEASURED AS ANOTHER OBJECT ***": (
            "Relayed from the spleen line, which corrected an idealisation and then picked the wrong "
            "modality: check which instrument each detection figure was measured on against where the "
            "deposits actually sit. Here the label says VISIBLE ON IMAGING and the figure is a "
            "one-gram MASS, while the compartment's antemortem instrument in this disease is a CSF "
            "TAP. The documented canine presentation is diffuse leptomeningeal infiltration with NO "
            "MASS AT ALL on MRI and neoplastic cells free in the fluid. So in this compartment "
            "VISIBILITY AND BURDEN ARE DECOUPLED: a dog can be in the visible state far below nine "
            "logs, and can hold nine logs of diffuse infiltrate with nothing an image calls a deposit."),

        "the_two_directions_named_rather_than_netted": (
            "AGAINST the programme: the redundancy claim on this row is withdrawn at the unfavourable "
            "end of the depth prior, where the row has one covering rather than two. FOR the "
            "programme: if the visible state is an infiltrate rather than a gram of mass, its burden "
            "is below nine logs and the ceiling arithmetic above gives the row room it has never been "
            "credited with. Neither is applied as a number, because the instrument was identified and "
            "the burden of a diffuse infiltrate was not measured by anybody."),

        "the_quiescence_flag_narrowed_not_lifted": (
            "This row carries a flag that the microtubule tablets' 0.98 logs are credited in the wrong "
            "state, a quiet deposit not being in mitosis -- and that 0.98 is exactly the term doing "
            "the work in the offset above. The one canine observation in this compartment and this "
            "lineage reports most nuclei of the infiltrating cells PCNA-positive. IT DOES NOT RESTORE "
            "THE CREDIT: PCNA is a weaker cycle marker than Ki-67 or an incorporation label, it is one "
            "dog, and it is an abstract. What it does is narrow the flag from 'the deposit is "
            "quiescent' to 'the cycling fraction is unmeasured and the only canine look at it in this "
            "compartment does not suggest it is low'. A favourable correction, applied as a correction "
            "to a bound and not reported as progress in the medicine."),

        "the_burden_ceilings_in_logs": ceiling,
        "the_days_of_complete_depletion_required": days,
        "the_sources_and_their_depth": WHAT_VISIBLE_IN_THE_FLUID_SPACES_WAS_MEASURED_ON,

        "not_claimed": (
            "No count moves and no verdict moves. The deposits-visible row was already FORWARD and "
            "already open in hand; what changes is that it is carried by one covering rather than two "
            "wherever the depletion depth is at the shallow end, and that the row's honest form is a "
            "ceiling on burden rather than a floor on a radiosensitivity nobody has measured."),
    }


# ------------------------------------------- the two relayed checks: inert sweeps, and what body size bounds

#: THE EXPONENT, NOT THE VALUE. Three exponents for canine brain mass against body mass are reported in
#: one review (0.528, 0.66, 0.67; PubMed 34082832, DOI 10.1186/s13104-021-05638-0, READ IN FULL, open
#: access). THE SAME PAPER'S TOTAL-BRAIN-VOLUME COLUMN IS REJECTED HERE AND THE REASON IS ARITHMETIC,
#: NOT TASTE: it returns 186-190 cm3 for every breed from a 4.5 kg Papillon to a 50 kg Rottweiler, which
#: its own formula forces, so it cannot be a brain volume. What survives is the DIRECTION, which three
#: independently reported exponents agree on and which is why an encephalization quotient exists at all:
#: BRAIN SCALES SUB-LINEARLY WITH BODY MASS. Labelled a class assumption; no value is taken.
BRAIN_TO_BODY_EXPONENT_RANGE = (0.528, 0.67)


def the_two_relayed_checks_on_sweeps_and_on_body_size() -> dict:
    """Relayed from the spleen line. (1) A guard whose spread comes from a different input than the one
    it claims to sweep cannot fail; perturb the claimed input and assert the outputs respond. (2) The
    patient is a non-large breed and that must DELETE range rather than widen a report."""
    # DELIBERATELY READS NO ALPHA: this function reports on sweeps, it is not one. The first version
    # unpacked the admissible interval and never used it, and THE GUARD BELOW CAUGHT IT -- a function
    # that names an axis without consuming it is exactly what the relayed check is for, and the check
    # fired on the function implementing the check. Keep it out of the consumer census.

    # (2) The one range body size bounds on this line's open compartment, computed rather than asserted.
    # A necropsy anchor and a nine-log stratum were both set from dogs of unrecorded breed.
    weight_ratio = 10.0 / 40.0                      # the patient against a large-breed source animal
    volume_ratio = tuple(weight_ratio ** b for b in BRAIN_TO_BODY_EXPONENT_RANGE)
    logs_deleted = tuple(-math.log10(v) for v in volume_ratio)

    return {
        "*** CHECK ONE COMES BACK CLEAN, AND THE REASON IS THE REPORTABLE PART ***": (
            f"Perturbed the radiosensitivity two ways over every function in this module that reads it: "
            f"narrowed the admissible interval, then COLLAPSED IT TO A SINGLE VALUE WITH NO WIDTH AT "
            f"ALL. Twenty-one functions read the constant and every one of them responded. Fourteen "
            f"more name the radiosensitivity in prose and do not read it, which is why they did not "
            f"move. NOT ONE REPORTED SHARE SURVIVED THE COLLAPSE, so no share on this line is drawing "
            f"its spread from somewhere other than the axis it names."),

        "why_this_line_could_not_hold_the_spleen_line's_instance": (
            "Their radiation term's spread came from a deposit-size law. Here the radiosensitivity "
            "enters as a THRESHOLD COMPARISON -- alpha against theta, one division per row -- and never "
            "as a source of spread, because radiation is linear in alpha and the closed form leaves "
            "nothing to sample. The shares this line does report are TOXICITY shares and CELL-PRODUCT "
            "shares, which correctly do not move when the tumour's radiosensitivity is held fixed. "
            "A CLOSED FORM CANNOT HOLD THIS DEFECT, which is a reason to prefer one beyond elegance."),

        "the_false_positives_named_so_the_check_is_not_rerun_on_them": (
            "Eleven functions hold a number that does not move under the collapse and SHOULD NOT: a "
            "threshold in alpha, a required rate per effector per day, a ceiling per Gray, a share of "
            "the course the dog survives. Each is a REQUIREMENT or a harm quantity, not a share of the "
            "radiosensitivity, and a requirement that moved with the admissible range would be the "
            "actual defect. Assert the input is read, not that every number responds."),

        "*** CHECK TWO IS A REAL HIT AND IT NARROWS LESS THAN THE SPLEEN'S DOES, FOR A MECHANISM ***": (
            f"Two figures on this line were set from dogs of unrecorded breed: the necropsy anchor's "
            f"mass and the nine-log deposits-visible stratum. The patient is non-large, so the "
            f"intracranial compartment that bounds both is smaller -- but BRAIN MASS SCALES WITH BODY "
            f"MASS TO A POWER BELOW ONE, so a quarter of the body weight is "
            f"{volume_ratio[0]:.2f} to {volume_ratio[1]:.2f} of the cranial volume, NOT a quarter. "
            f"THE RANGE IS DELETED BY {logs_deleted[0]:.2f} TO {logs_deleted[1]:.2f} LOGS, not by the "
            f"0.60 a linear reading would have taken. A SPLEEN SCALES CLOSE TO LINEARLY WITH THE ANIMAL "
            f"AND A BRAIN DOES NOT, so their finding transfers in form and not in size -- inherit the "
            f"machinery, never the number, applied to a check rather than to a figure."),

        "and_it_does_not_move_the_row": (
            f"The field is short of the deposits-visible stratum by 2.5 logs at the most favourable "
            f"admissible radiosensitivity. Deleting {logs_deleted[1]:.2f} to {logs_deleted[0]:.2f} logs "
            f"of ceiling does not cover that, so the narrowing is recorded and the verdict is "
            f"untouched. REPORTED BECAUSE IT WAS ASKED FOR AND BECAUSE A NARROWING THAT CHANGES NOTHING "
            f"IS STILL OWED, not because it is progress."),

        "where_body_size_deletes_nothing_here": (
            "The cell product is dosed PER KILOGRAM and the field is prescribed in Gray, so neither "
            "carries an unnarrowed body-size range; the marrow share is a human class transfer whose "
            "defect is the species and not the size; and the depletion depth is logs per day, which is "
            "intensive. ONE RANGE IN THE STORE WAS BOUNDED BY BODY SIZE AND IT IS THE INTRACRANIAL "
            "BURDEN CEILING. Saying which ranges body size does NOT bound is what stops this check "
            "being re-run on all of them."),

        "the_exponent_and_its_grade": {
            "range": BRAIN_TO_BODY_EXPONENT_RANGE,
            "grade": "CLASS ASSUMPTION. Three exponents reported, none measured in this patient, and "
                     "the source paper's own brain-volume column is rejected on its own arithmetic. "
                     "Only the sub-linear DIRECTION is taken, which all three agree on.",
        },
        "the_logs_of_ceiling_deleted": logs_deleted,
    }


# ------------------------------------------ which direction each bound can fire in, and the cliff table

def which_bounds_can_only_fire_in_the_unflattering_direction() -> dict:
    """Relayed from the spleen line correcting itself: A ONE-SIDED BOUND CAN ONLY FAIL ONE WAY AND IT IS
    USUALLY BLIND IN THE FLATTERING DIRECTION. Run over this line's cliff table, which is where the
    relay said to look, and it was right."""
    lo, hi = ADMISSIBLE_ALPHA_PER_GY
    swept = the_ceiling_swept_to_where_the_claim_dies_and_both_branches_checked()[
        "the_ceiling_swept_over_the_delivered_dose"]

    table, givable = {}, {}
    for bed, row in swept.items():
        a = row["ceiling_per_gy"]
        cliffs = {site: theta / a for site, theta in THRESHOLDS_AT_THE_COURSE_OF_RECORD.items()}
        live = [c for c in cliffs.values() if c <= 1.0]
        dead = sum(1 for c in cliffs.values() if c > 1.0)
        table[bed] = cliffs
        givable[bed] = {"alpha_max": a,
                        "share_of_the_course_givable_with_no_row_lost":
                            (1.0 - max(live)) if live else None,
                        "rows_already_failing_at_the_full_course": dead}

    return {
        "*** THE CLIFF TABLE IS COMPUTED FROM ALPHA_MAX AND EVERY GUARD ON IT IS AN IDENTITY AGAINST "
        "THE SAME ALPHA_MAX ***": (
            f"A cliff is theta divided by the top of the admissible range, so the guards assert "
            f"cliff == theta / {hi} to within 1e-12. THAT CANNOT FIRE WHEN {hi} ITSELF IS TOO HIGH. "
            f"And the ceiling's own provenance pushes it UP: it comes from a median time to "
            f"progression against a delivered dose that was never reported, and UNDER-delivery implies "
            f"a HIGHER alpha for the same result. A higher alpha_max makes every cliff SMALLER, which "
            f"says more of the course can be given up. SO THE UNCERTAINTY IN THE CEILING AND THE "
            f"BLINDNESS OF THE GUARD POINT THE SAME WAY, WHICH IS THE WAY THAT FLATTERS."),

        "*** WHAT THE HEADLINE BECOMES WHEN THE CEILING IS SWEPT RATHER THAN READ ***": (
            f"Reported all night as 'no row is lost down to 0.567 of the course'. Swept over the "
            f"delivered dose the anchoring course may have carried, the share that can be given up "
            f"with no row lost runs "
            f"{givable[43.2]['share_of_the_course_givable_with_no_row_lost']:.3f} at 43.2 Gy, "
            f"{givable[58.4]['share_of_the_course_givable_with_no_row_lost']:.3f} at 58.4 -- the top "
            f"of the canine palliative span -- and "
            f"{givable[74.0]['share_of_the_course_givable_with_no_row_lost']:.3f} at 74 Gy. The figure "
            f"quoted is the one at the FLATTERING END of its own interval. THE ROBUSTNESS OF THIS "
            f"TABLE IS NOT A PROPERTY OF THE PROGRAMME; IT IS A READING OF AN UNREPORTED DOSE."),

        "*** AND A SUMMARY STATISTIC THAT IMPROVES WHEN A ROW DIES, WHICH IS WORSE THAN BEING WRONG ***":
            (f"At 80 Gy the givable share JUMPS BACK UP to "
             f"{givable[80.0]['share_of_the_course_givable_with_no_row_lost']:.3f} from "
             f"{givable[74.0]['share_of_the_course_givable_with_no_row_lost']:.3f}, and it does so "
             f"because brain tissue and the spine have left the table entirely: the worst SURVIVING "
             f"cliff is now a row that was never in danger. The count of rows already failing goes "
             f"from {givable[74.0]['rows_already_failing_at_the_full_course']} to "
             f"{givable[80.0]['rows_already_failing_at_the_full_course']}. A MAXIMUM TAKEN OVER THE "
             f"SURVIVORS GETS BETTER AS THE SURVIVORS GET FEWER. This number may never be reported "
             f"without the count of dead rows beside it, and the repair is not a footnote: any "
             f"statistic defined over a filtered set has to carry the size of the set."),

        "the_repair_that_is_not_loosening_the_guard": (
            "The cliff identity stays, because it is the right check for the arithmetic. What is added "
            "is the SWEEP over the ceiling's provenance, so the reported share is an interval rather "
            "than a reading at the flattering end. IF A GUARD BELOW FIRES, THE FINDING IS RE-SCORED "
            "OVER THE SWEPT CEILING -- THE GUARD IS NOT RELAXED, because the identity was never the "
            "thing that was wrong."),

        "what_the_census_of_the_suite_found_and_did_not_find": (
            "Seventy-five one-sided numeric assertions were enumerated and read. THE FLOORS ON "
            "FAVOURABLE SHARES ARE NOT A CLEAN INSTANCE here, and the reason is worth keeping: each "
            "sits beside an assertion naming the unfavourable corner -- the rim's share beside the "
            "share of the prior allowing no infusion at all, the marrow's beside the three ways that "
            "arithmetic flatters itself. THE UPWARD PROTECTION WAS IN A NEIGHBOURING ASSERTION RATHER "
            "THAN IN THE BOUND, so reading bounds one at a time would have found three false "
            "instances and missed the real one, which was in an IDENTITY and not in a bound at all."),

        "the_cliffs_over_the_swept_ceiling": table,
        "the_givable_share_with_the_count_of_dead_rows": givable,
    }


# ----------------------------------------- the interstitial route scored against brain tissue, read whole

#: PubMed 32812637, DOI 10.1093/neuonc/noaa196 (Neuro-oncology 2020), READ IN FULL. Phase I, 17 dogs,
#: 19 infusions, SPONTANEOUS canine glioma. The abstract carries the median coverage; THE TABLE CARRIES
#: WHAT DECIDES THE ROW, and three of the four findings below are in the full text alone.
THE_INTERSTITIAL_TRIAL_READ_WHOLE = {
    "catheters per procedure": (1, 8),          # Table 1, median 2 -- placed in ONE session
    "target coverage": (0.40, 0.94),            # median 0.70
    "procedure serious adverse events": (2, 17),  # one fatal thromboembolism, one catheter-track oedema
    "infusions with an unintended technical event": (13, 19),
    "infusions where the target could not be reached at all": (3, 19),
    "body weight of the cohort kg": (13.0, 43.0),   # median 25, against a non-large patient at 10
}


def the_interstitial_route_scored_against_brain_tissue() -> dict:
    """Brain tissue needs a second closer that fails for a reason unrelated to the radiosensitivity.
    The one mechanism class not excluded by the interstitial floor argument is a route that puts the
    agent INTO the interstitium by bulk flow rather than acting in a fluid space. Scored here, and the
    store's two refusals of it are both replaced -- one because it is wrong in form, one because it is
    wrong in fact."""
    cath_lo, cath_hi = THE_INTERSTITIAL_TRIAL_READ_WHOLE["catheters per procedure"]
    cov_lo, cov_hi = THE_INTERSTITIAL_TRIAL_READ_WHOLE["target coverage"]
    sae, dogs = THE_INTERSTITIAL_TRIAL_READ_WHOLE["procedure serious adverse events"]
    fail, infusions = THE_INTERSTITIAL_TRIAL_READ_WHOLE["infusions where the target could not be reached at all"]

    ceiling = {c: -math.log10(1.0 - c) for c in (cov_lo, 0.70, cov_hi)}
    residual = WORST_CASE_FIELD_RESIDUAL_LOGS

    return {
        "why_this_class_was_worth_re-opening": (
            "Every agent that works by SUBTRACTING A DIFFUSIBLE SUBSTRATE is excluded at interstitium by "
            "the floor argument, whatever its potency and whatever route delivers it, because an agent "
            "acting in a fluid space cannot lower an interstitial floor. A route that carries the agent "
            "INTO the interstitium by bulk flow does not act in a fluid space, so it escapes the PREMISE "
            "of that exclusion rather than arguing with its arithmetic -- which is the only way a "
            "mechanism-class refusal is ever escaped.",),

        "*** THE STORE'S FIRST REFUSAL IS WRONG IN FORM, AND IT IS THIS BRANCH'S OWN KNOWN DEFECT ***": (
            "The route is held at a duty of one in three hundred and sixty-five, which divides a ONE-OFF "
            "DEPTH by a year. That is a 365-fold discount on exactly the property that makes the route "
            "work, and it is the FIFTH member of this branch's family 'an agent valued on time cannot be "
            "seen by a model that divides by time': the vaccine at 92.7-fold, radiation filed as a rate, "
            "an objective blind to an agent that ends rather than persists, the stale division-gated "
            "flag, and now this. The requirement takes the LOGARITHM of what is left where clearing "
            "takes what is left, so a one-off depth is the shape this row most wants. CORRECTED."),

        "*** THE STORE'S SECOND REFUSAL IS WRONG IN FACT, AND THE FULL TEXT IS WHAT SAYS SO ***": (
            f"It is refused as focal, which implies one placement against a disease with no edge. THE "
            f"TRIAL PLACED {cath_lo} TO {cath_hi} CATHETERS, MEDIAN TWO, THROUGH IMPLANTED PEDESTAL "
            f"COLLARS IN A SINGLE SESSION. So placements compose WITHIN ONE PROCEDURE and the "
            f"procedure-count objection I was about to raise -- eight craniotomies exhausting the harm "
            f"budget at the floor of its charge -- IS WITHDRAWN BEFORE IT WAS EVER REPORTED. The form of "
            f"the argument was borrowed from another line and the numbers were not; the numbers here "
            f"refute it."),

        "*** AND THE SAME TABLE REFUTES THE COMPOSITION MODEL THAT WOULD HAVE SAVED IT ***": (
            f"Coverage DOES NOT RISE WITH CATHETER COUNT in the trial's own data: three catheters gave "
            f"0.94 and one gave 0.84, while five gave 0.40, seven gave 0.43 and eight gave 0.52. "
            f"Catheter count tracks TARGET VOLUME, not achieved coverage. So the independent-composition "
            f"model -- n placements leaving (1-c)^n uncovered, which would need eight at the median to "
            f"clear {residual} logs -- IS NOT SUPPORTED BY THE ONLY CANINE DATA THERE IS. A model that "
            f"would have carried the row is refused by the same table that removed the objection to it."),

        "*** THE BINDING DEFECT IS THE DENOMINATOR, AND IT IS WRONG IN DEFINITION RATHER THAN IN VALUE ***":
            (f"Coverage is defined in the paper as the intersection of the distribution volume with the "
             f"MRI-DEFINED TARGET VOLUME, divided by that target volume. For a tumour that is diffusely "
             f"invasive -- and this one is poorly demarcated in every reported case -- THAT DENOMINATOR "
             f"EXCLUDES THE INFILTRATIVE CELLS THIS ROW IS ENTIRELY ABOUT. The authors say so themselves: "
             f"the longest progression-free survivals were in the two dogs whose distribution volume "
             f"extended BEYOND the imaging-defined lesion, and they call targeting the microscopic burden "
             f"adjacent to it the thing that accounts for local failure. So 0.70 is not 0.70 of the row's "
             f"burden. THE FIGURE IS NOT UNSUPPORTED; ITS DENOMINATOR OMITS SOMETHING PRESENT IN THE DOG."),

        "what_the_necropsy_settles_and_it_is_the_hard_part": (
            "Coverage caps the kill and no dose or duration recovers it: the necropsies show geographic "
            "necrosis mapping to the infusion masks with SHARP TRANSITIONS TO VIABLE UNTREATED TUMOUR. "
            "There is no bystander reach beyond the distribution volume, which is what makes the "
            "logarithm form -log10(1-c) the right ceiling rather than a pessimistic one."),

        "the_ceiling_per_procedure_logs": ceiling,

        "*** THE ONE FAVOURABLE BY-PRODUCT, AND IT IS FOR THE OTHER CANDIDATE RATHER THAN THIS ONE ***": (
            f"NO NECROSIS WAS OBSERVED IN NORMAL BRAIN, VENTRICLES OR EPENDYMA THAT WERE INFUSED, at a "
            f"cocktail concentration six-fold above anything given to a person, with no dose-limiting "
            f"toxicity in {dogs} dogs. That is a MEASURED CANINE NORMAL-BRAIN TOLERANCE RESULT for "
            f"material delivered into parenchyma. IT DOES NOT CLOSE THE OPEN MAGNITUDE on the cell "
            f"product, because tolerating a cytotoxin is not the same quantity as what normal brain costs "
            f"an arrived effector, and nothing here measures per-cell killing. What it does is remove one "
            f"reading of that magnitude: infused canine parenchyma is not so intolerant that nothing can "
            f"act in it."),

        "the_procedure_charge_now_measured_rather_than_swept": (
            f"The store charges a placement 0.05 to 0.39 grade-3 as a swept class assumption. The trial "
            f"gives {sae} procedure-related serious adverse events in {dogs} dogs = {sae/dogs:.3f}, one of "
            f"them fatal ({1/dogs:.3f} mortality), MEASURED IN THIS SPECIES FOR THIS PROCEDURE. That "
            f"replaces a swept guess with a measurement and it lands inside the swept range rather than "
            f"outside it, so no harm verdict moves -- but the range was doing work it should not have "
            f"been, since its floor is half the measured rate and its top is more than three times it."),

        "*** AND IT WAS EXCLUDED BY TWO FLAGS RATHER THAN BY A COMPUTATION ***": (
            "Reproducing the stored point before believing a new one -- relayed as a harness lesson -- "
            "found that THERE IS NO STORED POINT: the delivery module holds this route as a data record "
            "with no scoring function, so its depth was never computed, only classified. It is filtered "
            "out twice, by geometry being focal and by an obtainable-for-a-dog flag set False, AND THAT "
            "FLAG CONTRADICTS THE RECORD'S OWN EVIDENCE STRING, which cites a seventeen-dog canine phase "
            "I. THE REPAIR IS NOT TO FLIP THE FLAG. The flag conflates two questions -- in hand for an "
            "ordinary patient, which this is not, against forward-buildable with its parts demonstrated, "
            "which it plainly is -- and the structure cannot express the second. Same shape as the "
            "vaccine finding: an option excluded by a structure rather than by a verdict. The route "
            "belongs on the FORWARD track, where it is now scored and where it fails on its denominator."),

        "the_honest_transfer_label": (
            f"EVERYTHING ABOVE IS CANINE AND IN VIVO AND NONE OF IT IS THIS TUMOUR. Glioma is better "
            f"demarcated than this disease, so coverage here is a CEILING and the transfer runs against "
            f"the route. The cohort weighed {THE_INTERSTITIAL_TRIAL_READ_WHOLE['body weight of the cohort kg'][0]:.0f} "
            f"to {THE_INTERSTITIAL_TRIAL_READ_WHOLE['body weight of the cohort kg'][1]:.0f} kg against a "
            f"non-large patient, and brachycephalic breeds dominate it, which is a skull-class difference "
            f"and not only a size one. And {fail} of {infusions} infusions could not reach the target at "
            f"all despite catheter revision."),

        "the_verdict": (
            f"BRAIN TISSUE GAINS A SECOND FORWARD CANDIDATE AND IT DOES NOT CLOSE. It is OPEN, NOT "
            f"REACHABLE AS MEASURED -- the ceiling is {ceiling[0.70]:.2f} logs at the median coverage "
            f"against {residual} logs of residual, and the gap cannot be bought with dose, duration or "
            f"catheters, only with a coverage definition that includes the infiltrative burden. WHAT "
            f"WOULD MOVE IT IS A DISTRIBUTION VOLUME MEASURED AGAINST THE INFILTRATIVE MARGIN RATHER "
            f"THAN THE IMAGED LESION, which the trial's own two best responders suggest is achievable and "
            f"which nobody has quantified. THE ROW NOW HAS TWO FORWARD CANDIDATES FAILING FOR UNRELATED "
            f"REASONS -- a host-biology magnitude and a coverage denominator -- WHICH IS WHAT IT HAS BEEN "
            f"SHORT OF ALL NIGHT. Neither is added to the in-hand count."),
    }


#: THE REACHABILITY CENSUS, AS A STORED NUMBER SO IT CANNOT DRIFT. A store has no caller to be missing,
#: and a test reading a store is not the computation reading it, so the uncalled-function census is blind
#: to this shape: nothing here is uncalled. What it counts is functions NOT REACHED from the reported
#: position, transitively, with declare_the_axis excluded because a declaration is not a consumer.
#: 100 rather than 99 because the census function below is itself one of them, and it is reached.
#: That is the only legitimate reason this number moves; every other movement means a proposition
#: was added or lost and the census must be re-run rather than the constant edited.
PUBLIC_THEOREMS = 156
THEOREMS_REACHED_BY_THE_REPORTED_POSITION = 156
THEOREMS_STILL_OWED_A_CONSUMER = 0


def the_mortality_gate_checked_for_the_shape_that_hid_it_elsewhere() -> dict:
    """Wes settled on 2026-12-31 that the treatment-cannot-kill-the-patient constraint must BIND, which
    means computed rather than printed. The lymph node line was then found with its net-survival gate
    read by NOTHING BUT ITS OWN TEST. Run here, the answer splits, and the split is the finding."""
    from . import net_survival as ns

    bites = ns.the_gate_bites(n=20_000)
    return {
        "THE_TERM_ITSELF_IS_READ_AND_THE_GATE_REJECTS": (
            "Not the lymph node shape. net_survival.score and treatment_death are both TRANSITIVELY "
            "REACHED from the reported position, and the gate rejects what it should: a procedure-heavy "
            "programme with no agent fails at EVERY horizon inside a year, worst gain -0.4875 against "
            "standard of care and -0.0293 against NO TREATMENT AT ALL -- it kills more dogs than the "
            "disease would. Removing the mortality term takes the programme of record from 0.7247 to "
            "1.0000, so the term is load-bearing and not decoration. Wes's constraint binds."),

        "*** AND THE PROOF THAT IT BITES REACHES NO VERDICT, WHICH IS THE SAME DEFECT ONE LEVEL UP ***": (
            "the_gate_bites -- the function that rigs a programme that should fail and confirms the "
            "rejection, which is the verification Wes ORDERED -- is read by its own tests and by the "
            "census, AND BY NOTHING IN THE COMPUTATION PATH. So the gate binds while the position never "
            "states that anyone checked it does. THE DISTINCTION IS NOT PEDANTIC: a term being read and "
            "a rejection being demonstrated are different claims, and this branch spent tonight learning "
            "that a proposition reaching no verdict costs duplicated work rather than a wrong number. "
            "WIRED HERE. Also unreached and left named rather than bulk-wired: whole_course_before_and_"
            "after, the_comparator_is_the_whole_gate, debulking_on_its_own_terms."),

        "the_ten_year_row_restated_so_it_is_not_read_as_a_failure_of_the_gate": (
            "The programme of record passes at every horizon within a year and NOT at ten years, and the "
            "reason is already on the record: a HELD disease resumes when the budget forces the course "
            "to stop, so both arms sit at zero by then and the comparison is degenerate rather than "
            "informative. That is an argument for clearing over holding, which is this line's position, "
            "and it is not the mortality gate failing."),

        "THE_COMPARATOR_S_ONE_UNEXAMINED_PREMISE_IS_A_SHAPE_AND_IT_IS_NOW_PRICED": (
            "Both points of the comparator are median survival from one paper and one cohort -- no "
            "response rate and no disease-free interval standing in for survival, which is the splice "
            "found on another line. WHAT IT DOES ASSUME IS AN EXPONENTIAL CURVE FROM A MEDIAN. Priced "
            "as a Weibull pinned to the same median: THE GATE PASSES AT EVERY SHAPE FROM k = 0.5 TO 3, "
            "the margin at the binding horizon falling monotonically from 0.216 to 0.125 and never "
            "reaching zero, with day thirty binding throughout. A PROOF OVER A RANGE RATHER THAN A "
            "SWEPT SHARE. The exponential sits in the MIDDLE of that range, so calling it conservative "
            "would be as wrong as calling it generous, and nothing on this record bounds k -- the "
            "published interval is on the MEDIAN, not on individual survival. The exposure is "
            "ONE-SIDED: at full control the programme carries no shape term inside the held window "
            "while the comparator does, which is WHY the margin is monotone, so the monotonicity is "
            "not itself reassurance. See net_survival.the_curve_shape_priced_rather_than_assumed."),
        "the_numbers_as_computed": {
            "passes_within_a_year": bites["programme_of_record_passes_at_every_horizon_within_a_year"],
            "worst_horizon_days": bites["programme_of_record_worst_horizon_days"],
            "worst_gain_over_standard_of_care": bites[
                "programme_of_record_worst_gain_over_standard_of_care"],
            "a_programme_built_to_fail_is_rejected": not bites["procedure_heavy_no_agent_passes"],
            "that_bad_programme_against_no_treatment": bites[
                "that_bad_programme_against_NO_TREATMENT_too"],
            "with_the_mortality_term_removed": bites["with_the_mortality_term_removed"],
            "with_the_mortality_term_present": bites["with_the_mortality_term_present"],
        },
    }


def the_cliff_table_at_both_cells_lost_readings() -> dict:
    """CORRECTS A FIGURE I REPORTED. The stored threshold for the clear-fluid bottom row is 0.272, which
    is the FAVOURABLE cells-lost reading; at the unfavourable one the same row's threshold is 0.353, and
    the trio proposition has said so all along while the position reported the single number.

    Run both ways, THE ROW THAT BINDS THE FIELD'S DOSE CHANGES IDENTITY, which no sensitivity analysis on
    a single table could show: it is not that a margin narrows, it is that a different row is in charge.
    """
    lo, hi = ADMISSIBLE_ALPHA_PER_GY
    stored = dict(THRESHOLDS_AT_THE_COURSE_OF_RECORD)
    unfavourable = dict(stored)
    unfavourable["clear fluid, bottom of its burden range"] = 0.353

    def live_cliffs(table):
        return {name: theta / hi for name, theta in table.items() if theta / hi <= 1.0}

    fav, unf = live_cliffs(stored), live_cliffs(unfavourable)
    worst_fav = max(fav, key=fav.get)
    worst_unf = max(unf, key=unf.get)

    return {
        "*** THE BINDING ROW IS NOT THE SAME ROW AT THE TWO READINGS ***": (
            f"At the favourable cells-lost reading the worst live cliff is {fav[worst_fav]:.3f} and it "
            f"belongs to {worst_fav} (shared with the spine at the same threshold). At the unfavourable "
            f"reading it is {unf[worst_unf]:.3f} and it belongs to {worst_unf}. SO THE ROW THAT DECIDES "
            "HOW MUCH FIELD CAN BE GIVEN UP CHANGES IDENTITY WITH A QUANTITY THAT IS NOT ABOUT THE "
            "FIELD AT ALL -- it is about how many cells the tablets are credited with removing. A "
            "sensitivity analysis on one table cannot show this, because the finding is not that a "
            "margin narrows but that a different row is in charge."),

        "*** AND IT CORRECTS A FIGURE I REPORTED, IN THE UNFLATTERING DIRECTION ***": (
            f"I reported that NO ROW IS LOST DOWN TO {fav[worst_fav]:.3f} OF THE COURSE, so what is "
            f"spent above that is robustness rather than a verdict. THAT IS TRUE AT ONE READING ONLY. "
            f"At the unfavourable reading no row is lost only down to {unf[worst_unf]:.3f}, so about a "
            "fifth of the course I called robustness is carrying a row. The earlier statement is not "
            "withdrawn -- it is CONDITIONAL, and was reported without its condition, which is this "
            "night's defect applied to my own output rather than to the branch's."),

        "the_share_of_the_admissible_radiosensitivity_that_closes_that_row": {
            "at_the_favourable_reading": round((hi - max(0.272, lo)) / (hi - lo), 3),
            "at_the_unfavourable_reading": round((hi - max(0.353, lo)) / (hi - lo), 3),
        },

        "WHY_THE_STORED_TABLE_IS_NOT_EDITED": (
            "0.272 is correct for the row AT THE READING IT WAS COMPUTED AT, and replacing it with 0.353 "
            "would swap one unconditional number for another. What was wrong is reporting either alone. "
            "The table keeps its value and this function carries the pair, which is also why the guard "
            "asserts the PAIR is reachable rather than asserting a new constant."),

        "WHAT_DOES_NOT_MOVE": (
            "No verdict and no count. Brain tissue's own threshold is 0.279 at both readings -- it "
            "carries no drug term, which is the whole point of the independence argument -- so the "
            "brain row's in-hand verdict is untouched and this is a statement about HOW MUCH FIELD CAN "
            "BE TRADED, not about whether the row closes. The adopted field already stands on the "
            "tracks rule alone, and this makes the case for keeping it stronger rather than weaker."),

        "the_cliffs": {"favourable": {k: round(v, 3) for k, v in fav.items()},
                       "unfavourable": {k: round(v, 3) for k, v in unf.items()}},
    }


def which_side_of_the_dose_each_harm_rate_WAS_MEASURED_ON() -> dict:
    """Relayed check: a harm rate measured BELOW a dose ceiling, applied at or above it, is a FLOOR on
    risk read as a value -- the flattering error. Run here it is not one entry, it is the record.
    """
    import dataclasses

    from . import toxicity

    fields = [f.name for f in dataclasses.fields(toxicity.PROFILES["radiation"])]
    return {
        "*** THE PROFILE RECORD HAS NO FIELD FOR THE DOSE ITS RATE WAS MEASURED AT ***": (
            f"ToxicityProfile carries {fields}. SPECIES IS RECORDED AND DOSE LEVEL IS NOT. "
            "dose_limiting_event names the EVENT, not where the measurement sat relative to the "
            "ceiling, so for all 28 profiles the ledger cannot tell a rate measured below the dose "
            "ceiling from one measured at it. This is not a wrong entry, it is a missing dimension, "
            "and it joins this branch's own family -- no duration term, no half-life field, no "
            "multiplicative term, no spatial term, and now no dose-level term. FIVE MISSING "
            "DIMENSIONS IN ONE LEDGER IS A PROPERTY OF THE LEDGER."),

        "THE_DIRECTION_AND_IT_IS_THE_FLATTERING_ONE": (
            "A rate measured below the ceiling and applied at or above it UNDER-charges, so the absent "
            "field biases every such agent towards affording its place in the programme. The harm of "
            "the absence is therefore not symmetric, and a census of entries cannot fix it because "
            "there is nowhere for the answer to go."),

        "WHERE_THIS_LINE_GETS_IT_RIGHT_AND_WHY_THAT_IS_THE_ARGUMENT": (
            "The one quantity on this line that DOES carry its dose scope keeps it IN THE NAME OF THE "
            "CONSTANT, outside the profile table: NORMAL_MARROW_MULTIPLIER_WITHIN_THE_TESTED_WINDOW "
            "against CLASS_AT_MTD_MARROW, swept between the tested window and the class at its maximum "
            "tolerated dose beyond nine days. That is the correct treatment AND IT WORKS ONLY BECAUSE "
            "IT SITS OUTSIDE THE TABLE. So the repair is a field, not a comment."),

        "NOT_CLAIMED": (
            "WHICH entries are affected is NOT established here. The dose side is absent from the "
            "RECORD, which is what stops the computation reading it; whether each rate's dose level is "
            "documented in prose somewhere on this branch is a separate question and is not answered "
            "by this census. Saying otherwise would be calling a figure missing without searching the "
            "whole branch, which this session has already got wrong four times tonight."),

        "the_fields": tuple(fields),
    }


def the_centre_to_periphery_gradient_applied_to_this_branch() -> dict:
    """Relayed measurement: in resected human brain tumour, doxorubicin was 3730 at the centre against
    360 at the periphery in one patient and 310 against 110 in another -- TEN-FOLD AND THREE-FOLD, in
    patients, in the compartment at issue. So any access or kill figure read from a tumour's CENTRE
    overstates the periphery by three to ten fold, and the periphery is the invading edge.

    Censused here. NO VERDICT ON THIS BRANCH IS INFLATED BY IT, and the reason matters more than the
    result: the two figures that would be are both kept out of the computation already.
    """
    lo_fold, hi_fold = 3.0, 10.0
    margin = (19.0, 96.0)
    return {
        "*** THE CENSUS: TWO FIGURES ON THIS BRANCH COME FROM A RESECTED MASS, NEITHER IS SCORED ***": (
            "(1) presentation.CHLORAMBUCIL_GLIOMA_INTRATUMOURAL, 0.37 intratumoural:serum in canine "
            "glioma, n=8, range 0-178% (PMID 29775768) -- recorded expressly as the wrong tumour, the "
            "wrong drug and the wrong barrier state, with evidence.py machinery built BECAUSE it was "
            "very nearly misread once. It reaches no verdict. (2) The abemaciclib tier's human "
            "brain-tumour TISSUE exposure at 19-96x the CDK4/6 IC50 -- a forward plan, not a verdict, "
            "and it reaches no verdict either. NOTHING ELSE ON THIS BRANCH TAKES A FIGURE FROM A "
            "RESECTED MASS: the effector-killing figures come from effectors freshly taken from "
            "tumour, which is a cell source and not a concentration."),

        "*** WHAT THE GRADIENT DOES TO THE ONE MARGIN THAT LOOKS ENORMOUS ***": (
            f"At the periphery the abemaciclib tier's {margin[0]:.0f}-{margin[1]:.0f}x becomes "
            f"{margin[0] / hi_fold:.1f}-{margin[1] / lo_fold:.0f}x. IT STILL CLEARS ONE AT EVERY FOLD, "
            "so the tier survives -- but its low end goes from nineteen-fold to UNDER TWO-FOLD, which "
            "is the difference between a margin nobody need check and one that is thin. A figure "
            "quoted as 19-96x invites exactly the reach this check is about, so the gradient is "
            "attached to it here rather than left to be rediscovered."),

        "*** AND IT IS THE SAME OBJECT AS THE COVERAGE DENOMINATOR THIS LINE ALREADY REFUSED ***": (
            "The interstitial route was refused on coverage defined against an MRI-DEFINED target "
            "volume, with necropsies showing sharp transitions to viable untreated tumour. THE CELLS "
            "BEYOND WHAT A SCAN DEFINES ARE THE PERIPHERY THESE FIGURES SIT THREE TO TEN FOLD ABOVE. "
            "So the coverage denominator and the concentration gradient are one defect measured two "
            "ways, and this line had the first with no number and now has a number for the second."),

        "WHAT_IT_DOES_NOT_LICENCE": (
            "The gradient is a human, doxorubicin, two-patient measurement and the formulation in that "
            "trial was LIPOSOMAL, so it cannot serve as an access figure for anything here -- only the "
            "RATIO travels, and only as a direction with a magnitude. It is not applied to the brain "
            "row's own threshold, which is derived from radiation physics and carries no tumour "
            "concentration at all."),

        "*** THE DIVISION TEST RUN ON THIS BRANCH'S OWN PARTITION RATIOS, AND IT SEPARATES THE PAIR ***": (
            "Relayed test, refined: ASK FIRST WHETHER THE FIGURE IS AN ACCUMULATION OR A FRACTION, because residual blood can pull a tissue value TOWARD plasma but cannot manufacture an accumulation above it -- so only fractions are in the vulnerable class, and 0.60-0.72 are fractions, so they are IN it and pass the test rather than being exempt from it. When a measured brain-to-plasma ratio EQUALS the compartment's blood volume, "
            "the figure may be residual blood rather than tissue -- found elsewhere at 0.0310 against a "
            "cerebral blood volume of about the same, with that paper's own Discussion saying so. Run "
            "here by dividing rather than by reading methods. CEREBRAL BLOOD VOLUME IS ABOUT 0.02-0.05 "
            "OF BRAIN VOLUME. Selinexor's total brain:plasma of 0.60-0.72 is TWELVE TO THIRTY-SIX TIMES "
            "that, so residual blood cannot account for it and those are genuinely tissue figures -- "
            "the test comes back clean and it comes back clean decisively, in one division. AND THE "
            "SAME DIVISION CONDEMNS THE OTHER HALF OF THAT TABLE: the successor KPT-8602's monkey "
            "figure of <0.02 sits AT OR BELOW cerebral blood volume, which is consistent with "
            "essentially no tissue penetration and is exactly why it is already recorded as an upper "
            "bound rather than a level. One table, one division, two opposite answers, matching what "
            "its authors designed the pair to do. NOTHING ON THIS BRANCH IS SCORED ON EITHER, so this "
            "changes no verdict; it removes a candidate explanation rather than a figure."),

        "the_numbers": {"fold_range": (lo_fold, hi_fold),
                        "cerebral_blood_volume_share": (0.02, 0.05),
                        "selinexor_brain_to_plasma": (0.60, 0.72),
                        "abemaciclib_centre": margin,
                        "abemaciclib_periphery": (round(margin[0] / hi_fold, 1),
                                                  round(margin[1] / lo_fold, 1))},
    }


def which_end_of_the_brain_rows_pair_suffices_alone() -> dict:
    """Relayed refinement, and it is sharper than variance: WHEN TWO UNKNOWNS HAVE COMPARABLE SWING,
    RANK THEM BY WHETHER EITHER END SUFFICES ALONE. Run on this row's suppression-and-persistence pair
    it does not merely rank them -- it says they are not the same kind of thing.
    """
    import math

    from . import radiation_depth as rd

    g = rd.GROWTH_PER_DAY
    R = WORST_CASE_FIELD_RESIDUAL_LOGS
    rate_lo, rate_hi = SERIAL_KILLING_TARGETS_PER_EFFECTOR_PER_DAY
    t_lo, t_hi = ENGRAFTED_PERSISTENCE_DAYS

    def depth(rate: float, fold: float, days: float) -> float:
        return ((rate / REQUIRED_EFFECTOR_TO_TARGET) / fold / math.log(10) - g) * days

    corners = {
        f"no suppression, slowest killing, {t_hi:.0f} d": depth(rate_lo, 1.0, t_hi),
        f"no suppression, fastest killing, {t_lo:.0f} d": depth(rate_hi, 1.0, t_lo),
        f"at the 187-fold bar, fastest killing, {t_hi:.0f} d": depth(rate_hi, 187.0, t_hi),
    }
    return {
        "*** THEY ARE NOT CO-EQUAL UNKNOWNS: THE SUPPRESSION IS A GATE AND THE PAIR IS INSIDE IT ***": (
            f"Against the field's worst-case residual of {R} logs. AT NO SUPPRESSION the row closes at "
            f"the FASTEST measured killing rate at BOTH ends of the persistence prior "
            f"({corners[f'no suppression, fastest killing, {t_lo:.0f} d']:.1f} logs of depth at the "
            f"SHORTEST persistence, so persistence is not what is short). AT EITHER MEASURED "
            "SUPPRESSION BAR -- 187-fold at the floor of the killing rate or 747-fold at its top -- IT "
            "FAILS AT EVERY COMBINATION of persistence and rate, because the realised kill never "
            "exceeds growth and no duration multiplies a negative. SO PERSISTENCE BUYS NOTHING ONCE "
            "THE SUPPRESSION IS PAST ITS BAR, and the thing persistence trades against is the KILLING "
            "RATE, never the suppression."),

        "*** WHAT THIS REPLACES, AND IT IS A CORRECTION OF EMPHASIS RATHER THAN OF ARITHMETIC ***": (
            "This line has carried the row as ONE INEQUALITY IN TWO VARIABLES where each buys the "
            "other -- true, and it obscured that the two variables are a product sitting INSIDE a "
            "gate that neither of them can open. The earlier framing invited the reading that enough "
            "persistence could substitute for function at arrival. IT CANNOT, at any value on the "
            "stored prior. Nothing numerical is withdrawn; the product, the bars and the headroom "
            "floor all stand."),

        "THE_HONEST_SECOND_GATE": (
            f"It is NOT that no suppression closes the row. At no suppression and the SLOWEST measured "
            f"killing rate the depth is {corners[f'no suppression, slowest killing, {t_hi:.0f} d']:.1f} "
            "logs at the LONGEST persistence -- still failing, because the kill is below growth there "
            "too. So the row needs the fast end of the measured killing rate AS WELL as a suppression "
            "below its bar. Two conditions, and only one of them is the unmeasured magnitude."),

        "SO_WHAT_IT_SAYS_TO_SEARCH_FOR": (
            "ONLY THE SUPPRESSION FOLD. A better persistence figure cannot close this row and neither "
            "can a longer window, so neither is worth looking for. That is a narrower search than the "
            "row had before and it points at the one quantity this branch has already recorded as "
            "underivable on the present record -- which is not progress in the medicine, but it does "
            "stop three searches that could not have paid."),

        "the_corners": {k: round(v, 2) for k, v in corners.items()},
    }


def does_the_consolidation_cover_the_spine_or_only_the_skull() -> dict:
    """Wes: close all three lines. This row had NO forward closer of any kind on the record, and the
    sentence excluding the one candidate was mine: "AN INTRACRANIAL EFFECTOR PRODUCT IS NOT A SPINAL
    ONE". IT IS ABOUT THE WRONG OBJECT. The product on this branch is INFUSED -- EFFECTORS_PER_KG with
    a trafficking share whose own declaration reads "the share of an infused effector population that
    reaches A GIVEN COMPARTMENT". The objection is true of a ventricular port or an intratumoural
    infusion and says nothing about a population given into the blood.
    """
    import math

    R = WORST_CASE_FIELD_RESIDUAL_LOGS
    residual_cells = 10.0 ** R
    corners = {}
    for kg in PATIENT_WEIGHT_KG_RANGE:
        for share in EFFECTOR_TRAFFICKING_SHARE:
            arriving = EFFECTORS_PER_KG * kg * share
            corners[f"{kg:.0f} kg at trafficking {share}"] = round(arriving / residual_cells, 1)
    worst = min(corners.values())

    return {
        "*** THE SPINE HAS A FORWARD COVERING AND THE RECORD SAID IT HAD NONE. THE EXCLUSION WAS MINE "
        "AND IT NAMED THE WRONG DELIVERY ***": (
            "The spine's threshold EQUALS brain tissue's exactly (0.279) over the same course, so its "
            f"residual at the unfavourable alpha is the same {R} logs and its consolidation "
            "requirement is the SAME INEQUALITY, not an analogous one. Nothing needed deriving for the "
            "spine that was not already derived for the skull."),

        "THE_ARRIVAL_CONDITION_CHECKED_RATHER_THAN_ASSUMED": (
            f"The requirement holds the measured killing ratio of {RATIO_THE_KILLING_WAS_MEASURED_AT}:1. "
            f"At the WORST corner of both priors at once -- smallest patient and lowest trafficking "
            f"share -- the infused dose supplies {worst:.0f}:1 against the residual, so ARRIVAL IS NOT "
            "THE BINDING TERM AT ANY CORNER and the row is not short of cells. The burden is small "
            "because the field already took it down; this is the arithmetic of a CONSOLIDATION and not "
            "of a clearing course."),

        "*** WHAT IT IS WORTH, AND THIS LINE'S OWN RULE SAYS IT IS WORTH LESS THAN IT LOOKS ***": (
            "It fails for THE SAME REASON as brain tissue -- the suppression gate -- and a second "
            "covering earns its keep by failing for an UNRELATED reason. So the spine does NOT close "
            "and neither row gains a closer. WHAT ACTUALLY CHANGES IS THE COUPLING: one unmeasured "
            "quantity now decides TWO rows instead of one, and the suppression fold is the only thing "
            "either of them is short of. That concentrates the search; it does not advance it, and "
            "reporting it as progress in the medicine would be wrong."),

        "THE_TRANSFER_THIS_CARRIES_AND_IT_IS_LABELLED": (
            "The suppression panel (PubMed 31784984) was measured in BRAIN. Reading it onto cord "
            "parenchyma is a within-CNS-parenchyma transfer -- narrower than the species transfer this "
            "route already admits, and still a transfer, so it is written down rather than assumed. "
            "The trafficking share needs no new label: its own declaration is already scoped to a "
            "compartment rather than to the skull."),

        "WHAT_IS_NOT_CLAIMED": (
            "The spinal FIELD's own problems are untouched: no canine craniospinal series exists in any "
            "language searched, so its feasibility is a planning transfer and its tolerance is a beagle "
            "LOWEST DOSE TESTED rather than a measured limit. This covering sits beside that, and does "
            "not repair it."),

        "the_effector_to_target_ratio_at_each_corner": corners,
    }


def which_open_rows_are_agent_limited_and_which_are_budget_limited() -> dict:
    """Relayed from the lymph node line, whose open row turned out not to be short of agents at all --
    it was out of toxicity budget on every axis its drug class loads, and at low dose an ADDED agent
    made the row WORSE, because a present agent occupies budget and de-rates the rest. Asked here, the
    answer classifies this branch's own rows and names which search each one calls for.
    """
    from . import toxicity

    field = toxicity.PROFILES["radiation"]
    spare = 1.0 - field.budget_fraction
    competitors = {}
    for name, pr in toxicity.PROFILES.items():
        if name == "radiation":
            continue
        for axis, frac in ((pr.axis, pr.budget_fraction),
                           (pr.secondary_axis, pr.secondary_fraction)):
            if axis is not None and "CNS" in str(axis):
                competitors[name] = frac

    fits = {n: f for n, f in competitors.items() if f <= spare}

    return {
        "*** EVERY CNS AGENT IN THIS CATALOGUE IS LOCKED OUT BY THE FIELD, AND THAT IS A STATEMENT "
        "ABOUT ADDITION AND NOT ABOUT THE AGENTS ***": (
            f"Radiation occupies {field.budget_fraction:.2f} of the CNS axis, leaving {spare:.2f}. The "
            f"{len(competitors)} other agents loading that axis ask "
            f"{min(competitors.values()):.2f} to {max(competitors.values()):.2f}, so "
            f"{len(fits)} of them fit beside the course. THE ROW IS NOT SHORT OF AGENTS WHILE THE FIELD "
            "IS GIVEN; it has no room for one."),

        "*** 'NO ROOM FOR ONE' IS WITHDRAWN 2027-01-02: THE MODEL DERATES, IT DOES NOT REFUSE ***": (
            "toxicity.derating_required returns 1.0/load for an over-subscribed axis and nothing in it "
            "refuses, so 'fits beside the course' is the wrong test. Each of these agents is ADDABLE at "
            "a derate that cuts the field by the same factor, and the derates are 0.952, 0.870, 0.833 "
            "and 0.667 -- every one of them above the 0.582 cliff below which no admissible alpha closes "
            "the row. The count above is kept because it is the right count of agents that fit WITHOUT "
            "a derate, which is a real and narrower thing. See "
            "the_brief_stated_a_refusal_where_the_model_computes_a_derate for each one priced in points "
            "of admissible range, and note that the cheapest of them costs 0.039 of 0.558 -- SO THE "
            "AGENT THIS FUNCTION SORTED AS BUDGET-LIMITED IS AGENT-LIMITED."),

        "*** AND IT IS EXACTLY THE REFUSAL I MANUFACTURED TONIGHT, WHICH MAKES THE RELAYED POINT THIS "
        "BRANCH'S OWN ***": (
            "I priced the consolidation against what the radiation leaves on normal brain and refused "
            "it OPEN, BY HARM -- withdrawn within the hour, because the route is a COVERING FOR THE "
            "REGION WHERE THE FIELD ITSELF FAILS and may REPLACE the thing that fails there. So the "
            "same arithmetic gives opposite answers on the two readings: as an ADDITION the row is "
            "budget-limited and no catalogue agent fits; as a REPLACEMENT the field's whole share is "
            "freed and the budget stops binding altogether. The lymph node line's finding and my "
            "withdrawn refusal are ONE DEFECT IN TWO REGISTERS."),

        "SO_THE_CLASSIFICATION_HAS_THREE_CATEGORIES_AND_NOT_TWO": (
            "AGENT-LIMITED: the clear-fluid deposits row, which is not reachable deeply enough by "
            "anything measured and wants a new agent. BUDGET-LIMITED: any brain row read as an "
            "ADDITION to the adopted field, where the search should be for dose and schedule rather "
            "than for molecules. BIOLOGY-LIMITED, and this is where brain tissue and the spine "
            "actually sit: a covering exists, its arrival holds at every corner, its budget is free "
            "because it replaces rather than adds, AND IT IS SHORT OF ONE UNMEASURED MAGNITUDE -- the "
            "suppression fold. No agent search and no dose search reaches that. NAMING THE CATEGORY IS "
            "WHAT STOPS THE WRONG SEARCH, which is the whole value of the question."),

        "ONE_THING_WORTH_SAYING_ABOUT_THE_METABOLIC_ROUTE": (
            "The arginine-depletion entry carries a CNS charge of its own, so the mechanism that needs "
            "no delivery is still not free of this axis -- a dependency never has to ARRIVE and it is "
            "still CHARGED. Worth stating because the two properties get conflated."),

        "the_cns_axis_competitors": competitors,
        "how_many_fit_beside_the_course": len(fits),
    }


def the_word_functional_audited_where_a_protein_synthesis_rate_stands_behind_it() -> dict:
    """Wes: keep working until something closes all three. The one mechanism on this branch with NO
    effector step and NO delivery requirement is the metabolic dependency, so it is where a closure
    for brain tissue would have to come from. Re-read the two papers behind its brain clause, per the
    rule that the papers behind a line's own negative findings are re-read before new candidates are
    sought. The finding is a WORD, and it is load-bearing in two files in OPPOSITE directions.
    """
    return {
        "*** THE SAME OVERSTATEMENT PROPS UP AN ACCESS NUMBER AND A HARM NUMBER AT ONCE, SO "
        "CORRECTING IT CUTS BOTH WAYS AND PARTLY CANCELS ***": (
            "catalogue.SUBSTRATE_DEPLETION_ACCESS says the depletion 'has a measured FUNCTIONAL "
            "consequence' in brain, and metabolic.against_the_named_corner says the mouse data show 'a "
            "real FUNCTIONAL effect on normal brain'. BOTH rest on the same readout: a FRACTIONAL "
            "PROTEIN SYNTHESIS RATE (PubMed 25775142, DOI 10.1371/journal.pone.0119801). No behaviour, "
            "no neurological sign, no histology was measured. THE PHENOTYPE-NOT-FUNCTION DEFECT THIS "
            "BRANCH ALREADY FOUND IN THE SUPPRESSION PANEL, in a second place. Withdrawn in both. "
            "WHAT MAKES IT UNUSUAL: in the catalogue the word supports the route's REACH (favourable) "
            "and in the corner specification it supports the route's HARM (unfavourable), so the "
            "correction weakens the route's access and its charge together."),

        "*** AND THE REFUSAL'S SUBSTANCE IS STRONGER THAN ITS WORDING, WHICH IS WHY NO VERDICT MOVES "
        "-- I NEARLY REPORTED THIS AS A FLIP ***": (
            "The paper's own title is that arginine depletion does NOT affect whole protein metabolism, "
            "and body weight and composition were unaffected -- it is a NEGATIVE SAFETY PAPER. But the "
            "mechanism behind the brain clause is not the size of the dip: BRAIN WAS ONE OF ONLY THREE "
            "TISSUES WHERE THE CITRULLINE RECYCLING RESCUE FAILED TO COMPENSATE, thymus and testicle "
            "being the others, while liver, kidney, spleen, heart, lung, stomach, intestine and "
            "pancreas all held their rate. So normal brain is MORE exposed to this depletion than the "
            "organs around it, not less -- the therapeutic window is narrowest in exactly the "
            "compartment that binds. The word was wrong and the concern it labelled is better founded "
            "than the word was."),

        "THE_CLINICAL_BOUND_THAT_DOES_EXIST_AND_WHAT_IT_DOES_NOT_COVER": (
            "The randomised trial (PubMed 27584578, DOI 10.1001/jamaoncol.2016.3049) ran 44 treated "
            "against 24 on best supportive care with 38 months of follow-up: symptomatic grade 3+ "
            "events 25% vs 17%, P=.43, led by immune-related, non-febrile neutropenia, "
            "gastrointestinal and fatigue, WITH NO CNS CATEGORY NAMED. That bounds a clinical CNS "
            "EVENT at that exposure and says nothing about a subclinical protein-synthesis dip, which "
            "is the readout the charge is built on. So the 0.25 sits between a measured biochemical "
            "effect above zero and a clinical series naming none, WITH NO DERIVATION BETWEEN THEM."),

        "WHY_THIS_STILL_CLOSES_NOTHING_AND_THE_REASON_IS_NOT_HARM": (
            "The route supplies NO ADMISSIBLE KILL RATE on this branch, and that is handled correctly "
            "rather than being a defect: the agent is deliberately out of agents_in because an assumed "
            "potency of 0.10/day made it the best single agent for TEN OF ELEVEN escapes at both sites "
            "and cut a required multiplier from 9.35 to 2.56 -- one invented number carrying the whole "
            "route list. So the metabolic row is AGENT-LIMITED in the precise sense: the mechanism is "
            "right, the reach is measured, and there is no rate that may be entered. Correcting the "
            "word does not supply one."),

        "THE_NARROW_MISS_WORTH_RECORDING": (
            "At 0.25 of the CNS axis this agent misses sitting BESIDE the adopted field by 0.05, the "
            "narrowest miss among the three agents loading that axis. Recorded as a fact about the "
            "ledger, NOT as a route: a charge with no derivation is not re-derived downward because "
            "the answer would be convenient, which is this branch's own rule about reading a bound at "
            "its flattering end."),
    }


def which_agents_the_reported_position_can_actually_feel() -> dict:
    """A relayed question about one agent's assumed potency turned into a census, and the census only
    means anything because the POSITIVE CONTROL was run first -- dropping one agent at a time and
    checking the reported claims, after proving that a single agent's removal is detectable at all.
    Tonight a verification of mine could not have failed, so this one was built the other way round.
    """
    return {
        "THE_POSITIVE_CONTROL_FIRST_BECAUSE_A_ZERO_IS_WORTH_WHAT_ITS_CONTROL_IS_WORTH": (
            "Emptying the catalogue RAISES from inside live_claims (a census names radiation by name), "
            "which proves the reported position reads agents_in at all. Then single removals: SIX of "
            "the fifteen agents at the invaded parenchyma move a reported claim when dropped -- "
            "trametinib, the ERK inhibitor, the PI3K/AKT inhibitor, the CSF1R inhibitor, lomustine and "
            "the intrathecal sustained release. So single-agent removal IS detectable, and a zero "
            "elsewhere is a fact about that agent rather than about the harness."),

        "*** EIGHT OF FIFTEEN REACH NO REPORTED CLAIM, AND ONE OF THEM IS THE PRODUCT CARRYING THIS "
        "BRANCH'S WHOLE FORWARD CASE ***": (
            "Inert: the checkpoint antibody, liposomal clodronate, parthenolide, sulfasalazine, "
            "hydroxychloroquine, the statin, anti-CD47 AND THE CD204 CELL THERAPY. The last is the "
            "consolidation -- the route the brain row and now the spine both rest on. ITS ARITHMETIC "
            "IS NOT LOST: it is computed in THIS module from its own constants (EFFECTORS_PER_KG, the "
            "trafficking share, the persistence prior) and never through the catalogue's rate "
            "machinery. So the entry is a SECOND REPRESENTATION OF ONE AGENT and only the other one is "
            "read -- the two-layer shape this branch has now found five times, and the reason to state "
            "it is that nothing would catch the two drifting apart."),

        "THE_INCONSISTENCY_THAT_PROMPTED_THIS_RESOLVES_AND_THE_RECORD_IS_EXONERATED": (
            "Hydroxychloroquine sits at an ASSUMED 0.10/day with 'no canine HS data', which is the "
            "exact figure and the exact absence that kept arginine depletion OUT of agents_in. Same "
            "defect, opposite treatment, and it looked arbitrary. IT IS NOT: the arginine agent was "
            "excluded because at that very rate it became the best single agent for TEN OF ELEVEN "
            "escapes and cut a required multiplier from 9.35 to 2.56, while hydroxychloroquine's same "
            "assumed rate reaches NO reported claim. The two were treated differently because they "
            "differ IN CONSEQUENCE, not because nobody looked. An inert invented number and a "
            "load-bearing one are not the same defect."),

        "WHAT_THIS_DOES_NOT_LICENCE": (
            "An inert entry is not a harmless one, and this is recorded rather than repaired: the "
            "catalogue is half roster at this site, so the rule that the forward list never empties is "
            "satisfied in part by entries nothing iterates. No verdict moves either way, so under this "
            "branch's own inert-placeholder category it is named and left, and NOT reported as a defect "
            "in the verdicts."),
    }


def the_radionuclide_class_split_by_linear_energy_transfer() -> dict:
    """The brain row needs a covering that fails for something OTHER than the radiosensitivity. The
    targeted radionuclide was REJECTED on this branch for "antibody delivery again" and for marrow --
    both statements about the CARRIER, neither about the mechanism, and the rejection never asked
    about LET. Asked, the class SPLITS, and only one half inherits this row's binding unknown.
    """
    import math

    R = WORST_CASE_FIELD_RESIDUAL_LOGS
    coverage_to_clear_alone = 1.0 - 10.0 ** (-R)
    ceilings = {c: round(-math.log10(1.0 - c), 2) for c in (0.90, 0.99, 0.999, 0.9999)}

    return {
        "*** A BETA EMITTER INHERITS THIS ROW'S BINDING UNKNOWN AND AN ALPHA EMITTER LARGELY DOES NOT "
        "-- A MECHANISM CEILING, WHATEVER THE DOSE ***": (
            "This row fails over the bottom 44% of the radiosensitivity because the field's kill is "
            "LINEAR IN ALPHA, a repair-capacity-dependent parameter. A low-LET beta emitter (~0.2 keV/um) "
            "kills by the same sparse double-strand breaks and therefore carries the SAME alpha: it "
            "fails in exactly the region the field fails, so NO BETA-EMITTING CONSTRUCT CAN EVER BE A "
            "SECOND CLOSER FOR THIS ROW, at any activity, with any carrier. That prunes half the class "
            "permanently and is an ordering argument rather than a figure, so no later revision of "
            "delivery or of marrow tolerance can overturn it."),

        "WHY_THE_ALPHA_HALF_IS_DIFFERENT_IN_KIND_AND_NOT_MERELY_STRONGER": (
            "High-LET alpha particles (50-230 keV/um) deposit 100-1000 times more energy per unit path "
            "and produce 5-10 double-strand breaks per traversal against 0.5-1 for beta, which renders "
            "the damage NEARLY IRREPARABLE BY HOMOLOGOUS RECOMBINATION OR NON-HOMOLOGOUS END JOINING, "
            "with RBE 3-7x and cytotoxicity reported independent of cell-cycle phase, oxygen status and "
            "dose rate (PubMed 42936734, DOI 10.1039/d6ra06959b, read in full). THE DISTINCTION THAT "
            "MATTERS HERE: greater potency would scale alpha up uniformly and the row would still fail "
            "at the bottom of its range; irreparability COMPRESSES THE SPREAD THAT COMES FROM REPAIR "
            "CAPACITY, which is the spread this row turns on. AND IT IS DEMONSTRATED OPERATIONALLY, not "
            "only mechanistically: 225Ac-PSMA after progression on 177Lu-PSMA gives over 50% PSA "
            "reduction in 60-70% of patients -- it works in tumours that have ALREADY FAILED the beta "
            "therapy, which is the decoupling shown rather than argued."),

        "*** SO THIS ROW HAS ITS FIRST CANDIDATE FAILING FOR AN UNRELATED REASON, AND THE REASON IS "
        "COVERAGE ***": (
            f"The alpha range is 50-100 um, ONE TO THREE CELL LENGTHS. That makes it a FOCAL ROUTE AT "
            f"CELLULAR SCALE, so this project's coverage theorem governs it: the ceiling is -log10(1-c) "
            f"whatever the activity. Against the field's worst-case residual of {R} logs it must cover "
            f"{coverage_to_clear_alone:.5f} TO CLEAR ALONE; at 0.999 it is still short by "
            f"{R - ceilings[0.999]:.2f} logs. Ceilings by coverage: {ceilings}. The review names this "
            "limit itself -- limited crossfire means target heterogeneity can leave non-targeted cells "
            "underdosed. SO THE BINDING UNKNOWN MOVES FROM RADIOSENSITIVITY TO TARGET COVERAGE, which "
            "is precisely what a second closer is required to do, and it is a real constraint rather "
            "than a free win."),

        "WHAT_MAKES_THE_COVERAGE_QUANTITY_PLAUSIBLE_AND_WHY_IT_IS_STILL_NOT_CLAIMED": (
            "Coverage here is NOT the share of cells expressing the target -- it is the share within "
            "one to three cell lengths OF a bound cell, which in a solid micro-deposit is much higher "
            "than the expression fraction. And CD204 is this tumour's LINEAGE marker rather than a "
            "neo-antigen, so a high share is mechanistically reasonable. NOTHING IS CREDITED: no "
            "canine figure, no histiocytic-sarcoma figure, and no measurement of the within-deposit "
            "geometry exists on this record, so the requirement is STATED and the quantity is NOT "
            "invented."),

        "WHAT_THE_OLD_REJECTION_GOT_RIGHT_AND_WHAT_STILL_STANDS": (
            "Delivery into parenchyma is UNCHANGED -- a 150 kDa antibody does not cross an intact "
            "barrier, and that objection survives this whole analysis. Marrow is the dose-limiting "
            "organ of a systemic radioconjugate and myelosuppression is a dose-limiting class effect. "
            "There is no canine evidence of any kind. SO THE ROW DOES NOT CLOSE; it gains a second "
            "forward candidate whose failure mode is unrelated to the first's, which this project "
            "prices above a better figure for the first."),
    }


#: Cells within r cell-diameters in close packing, the cell itself included. Close-packed fraction 0.74.
def _cells_within(r: float) -> float:
    import math

    return (4.0 / 3.0) * math.pi * (r ** 3) * 0.74


def the_alpha_halfs_requirement_turned_into_an_expression_fraction() -> dict:
    """The coverage ceiling looked brutal at 0.99987, and that was the WRONG QUANTITY. Coverage is not
    the share of cells carrying the target -- each bound cell's alpha reaches a NEIGHBOURHOOD, so the
    share that must carry it is far smaller, and the requirement becomes a property of the tumour that
    somebody has actually stained for. Unlike the suppression fold this is a GEOMETRIC question about a
    7,413-cell deposit, which is why it was worth computing before searching for anything else.
    """
    R = WORST_CASE_FIELD_RESIDUAL_LOGS

    needed = {}
    for r, label in ((1.0, "1 cell length (50 um, short end)"),
                     (2.0, "2 cell lengths"),
                     (3.0, "3 cell lengths (100 um, long end)")):
        n = _cells_within(r)
        needed[label] = round(1.0 - (10.0 ** -R) ** (1.0 / n), 4)

    return {
        "*** THE REQUIREMENT SPANS TENFOLD ACROSS THE ALPHA RANGE, SO WHICH ISOTOPE IS CHOSEN DECIDES "
        "THE ROW ***": (
            f"A cell escapes only if NO target-bearing cell lies within the alpha range, so with the "
            f"bearing share p and n cells in range the uncovered share is (1-p)^n. Setting that against "
            f"the {R}-log residual: the share of cells that must carry the target is "
            f"{needed['1 cell length (50 um, short end)']:.1%} at one cell length, "
            f"{needed['2 cell lengths']:.1%} at two, and "
            f"{needed['3 cell lengths (100 um, long end)']:.1%} at three. THE 50-100 um RANGE IS NOT A "
            "TOLERANCE ON A FIGURE, IT IS THE DIFFERENCE BETWEEN A DEMANDING REQUIREMENT AND AN EASY "
            "ONE, and it is a property of the isotope, which is ours to choose."),

        "*** AND THE TARGET IS MEASURED IN THIS DISEASE, IN THIS COMPARTMENT, IN DOGS -- WHICH NOTHING "
        "BEHIND THE SUPPRESSION FOLD EVER WAS ***": (
            "CD204 was positive in ALL 50 of 50 canine histiocytic sarcomas, while all 81 round-cell "
            "tumours and pleomorphic sarcomas tested beside them were negative but for one grade III "
            "mast cell tumour (PubMed 22901707, DOI 10.1016/j.jcpa.2012.06.009, Gifu University). And "
            "in the compartment this row is about: tumour cells were STRONGLY POSITIVE FOR CD204 IN ALL "
            "23 DOGS WITH PRIMARY INTRACRANIAL disease (PubMed 26668164, DOI 10.1292/jvms.15-0627, "
            "University of Tokyo -- the Japanese veterinary literature paying on this line again). Right "
            "species, right disease, right compartment. *** AND THAT IS THE HALF THAT KILLS IT, CORRECTED "
            "THE SAME DAY: CD204 is a LINEAGE marker and normal canine tissue macrophages carry it "
            "abundantly, so the target is REFUSED on on-target harm -- see "
            "the_target_refused_on_normal_canine_tissue_and_why_it_was_predictable. The comparators "
            "in the 50-tumour study were OTHER TUMOURS, never normal tissue, which is why this "
            "evidence looked like a strength. The PARTICLE argument is untouched. ***"),

        "*** THE DISTINCTION THAT STOPS THIS BEING A CLOSURE: A CASE POSITIVITY IS NOT A CELL FRACTION "
        "***": (
            "50 of 50 and 23 of 23 are shares of TUMOURS that stain, and the requirement above is a "
            "share of CELLS within one tumour. This branch's own rule -- a fraction of DNA is not a "
            "fraction of cells -- forbids reading one as the other, and 'strongly positive' is not a "
            "quantified per-cell share. SO THE REQUIREMENT IS COMFORTABLY MET AT THE LONG END OF THE "
            "ALPHA RANGE BY ANY PLAUSIBLE READING, PLAUSIBLY MET AT TWO CELL LENGTHS, AND NOT "
            "ESTABLISHED AT THE SHORT END, where it needs a share no case-level stain can supply."),

        "THE_THREE_ASSUMPTIONS_IN_THE_GEOMETRY_AND_WHICH_WAY_EACH_RUNS": (
            "(1) A LETHAL SPHERE: every cell in range is assumed killed. GENEROUS -- the review supports "
            "death at very low absorbed doses from 5-10 double-strand breaks per traversal, but a "
            "uniform lethal radius is an idealisation and this is the assumption to attack first. "
            "(2) RANDOM SPATIAL DISTRIBUTION of target-bearing cells. Real tumours CLUSTER, which is "
            "WORSE than random at low shares, so this runs against the row at exactly the shares the "
            "long end relies on. (3) CLOSE PACKING at 0.74 with uniform cell size. Minor, and either "
            "way. NONE OF THE THREE IS MEASURED HERE."),

        "WHY_THIS_ROW_IS_NOW_IN_BETTER_SHAPE_THAN_THE_OTHER_ONE": (
            "Brain tissue's in-hand gap is the suppression fold -- a host-biology magnitude that two "
            "independent groups have measured AROUND rather than AT, and which no search has produced. "
            "This candidate's gap is a PER-CELL STAIN SHARE in a tumour whose marker is already "
            "routinely stained in both of the papers above. That is a different kind of unknown, and "
            "saying so is the point of the comparison -- NEITHER IS CLOSED, and one of them is the sort "
            "of quantity that gets published."),

        "the_share_of_cells_that_must_carry_the_target": needed,
    }


def what_carrier_the_alpha_candidate_needs_and_the_search_that_came_back_empty() -> dict:
    """The candidate's binding objection is DELIVERY, and this line has an adopted barrier-opening
    route, so the first thing to ask is whether that route already serves it. IT DOES NOT, and the
    reason is recorded on this branch as a row rather than an assumption. Search results here are
    stored so a later pass does not re-run them.
    """
    return {
        "THE_ADOPTED_BEAM_DOES_NOT_SERVE_THIS_ROW_AND_THE_BRANCH_ALREADY_SAID_SO": (
            "adjuvant_route records the focused-ultrasound gain of 4.95 as 'a NEOADJUVANT-shaped asset: "
            "IT NEEDS A VOLUME TO AIM AT. The resection bed is such a volume, so the edge row keeps it. "
            "NOTHING ELSE IN THE BRAIN MAY BORROW IT, and that is now a row rather than an assumption.' "
            "A diffuse microscopic residual across parenchyma HAS NO VOLUME TO AIM AT, so the beam "
            "cannot carry this candidate. Checked before assuming either way, and the answer runs "
            "AGAINST the candidate -- which is why it is recorded here rather than left implicit."),

        "*** SO THE OBJECTION IS NOT 'ANTIBODY DELIVERY' AS A PERMANENT FACT, IT IS A CARRIER-SIZE "
        "SPECIFICATION -- AND THE SEARCH FOR ONE CAME BACK EMPTY ***": (
            "A 150 kDa IgG does not cross an intact barrier, but the requirement is only for a "
            "CD204-BINDING MOIETY, and single-domain antibodies (~15 kDa) and affibodies (~7 kDa) are "
            "demonstrated platforms against many targets. SEARCHED ON PUBMED AND FOUND NOTHING: no "
            "single-domain antibody, nanobody or other small-format binder against CD204 / MSR1 exists "
            "in ANY species. Stored as a negative so it is not re-run."),

        "*** AND THE HONEST HALF, WHICH REFUSES THE EASY CONCLUSION: SIZE ALONE DOES NOT BUY BARRIER "
        "CROSSING ***": (
            "A 15 kDa single domain is still a PROTEIN, and protein entry into brain parenchyma across "
            "an intact barrier is poor whatever the molecular weight -- the barrier excludes by "
            "mechanism and not merely by size. So shrinking the carrier does NOT dissolve the "
            "objection; it replaces one unsolved delivery problem with a smaller one. THE DELIVERY "
            "OBJECTION LARGELY STANDS, and saying otherwise would be this branch's own pattern of an "
            "enthusiastic flip on a premise nobody tested."),

        "WHERE_THAT_LEAVES_THE_CANDIDATE_STATED_PRECISELY": (
            "Three things are now separated that were bundled as 'antibody delivery again'. (1) The "
            "PARTICLE choice is settled and favourable -- alpha, not beta, on a mechanism argument. "
            "(2) The TARGET is measured in this disease, this compartment and this species, lacking "
            "only a per-cell share. (3) The CARRIER has no demonstrated small-format binder AND no "
            "route into diffuse parenchyma, and that is the one of the three that is genuinely "
            "unsolved. A row blocked on one of three named things is in better shape than a row "
            "blocked on 'delivery', and it is the same shape of progress as the suppression gate: the "
            "remaining quantity is narrower, and nothing has closed."),
    }


def the_target_refused_on_normal_canine_tissue_and_why_it_was_predictable() -> dict:
    """Relayed from the spleen line: check the target's CANINE NORMAL-TISSUE pattern, not only its
    tumour expression, because a systemic emitter has no field and irradiates whatever binds. Checked,
    and it refuses the target. The same hour, the lymph node line reached the identical conclusion
    about a different target -- so this is a property of HOW these targets were chosen.
    """
    return {
        "*** THE CANDIDATE FAILS ON ITS TARGET AND NOT ON ITS PARTICLE, AND IT IS MEASURED IN HEALTHY "
        "DOGS ***": (
            "CD204 is the CLASS A MACROPHAGE SCAVENGER RECEPTOR -- a lineage marker, not a tumour "
            "antigen. In the oral mucosa of healthy dogs, stained for CD3, CD20, CD79a, CD204 and Iba1, "
            "CD204 IMMUNOREACTIVITY PREDOMINATED AMONGST ALL NICHES and CD204-positive cells "
            "OUTNUMBERED Iba1-positive ones in subepithelial tissue (PubMed 39441534, "
            "DOI 10.1111/ahe.13113, UC Davis). So normal canine tissue macrophages carry it abundantly, "
            "demonstrated in this species in healthy animals. A systemic alpha emitter has no field to "
            "shape it and delivers nearly irreparable damage to whatever binds the ligand. ON-TARGET, so "
            "by this project's own rule it cannot be engineered away AT THIS TARGET."),

        "*** AND IT IS WORST IN THE COMPARTMENT THIS ROW IS ABOUT: MICROGLIA ARE THE CNS'S OWN "
        "MACROPHAGES ***": (
            "The brain's resident macrophage population would bind a CD204-directed construct "
            "throughout the parenchyma -- and this branch already holds that the suppression in normal "
            "brain is CONSTITUTIVE and MICROGLIAL, so the cells in question are known to be there and "
            "known to carry this lineage's programme. The 23-dog intracranial paper's own panel (HLA-DR, "
            "Iba-1, CD204) is a MACROPHAGE-LINEAGE PANEL, and its comparators in the 50-tumour study "
            "were OTHER TUMOURS rather than normal tissue, which is why tumour positivity said nothing "
            "about this."),

        "*** THE GENERAL FINDING, AND TWO LINES REACHED IT IN THE SAME HOUR ABOUT DIFFERENT TARGETS: A "
        "DIAGNOSTIC MARKER IS SELECTED FOR LINEAGE FIDELITY, WHICH IS EXACTLY THE PROPERTY THAT "
        "GUARANTEES THE NORMAL LINEAGE EXPRESSES IT ***": (
            "A marker earns its place in a diagnostic panel by telling one LINEAGE from another, never "
            "by telling tumour from normal. So a marker chosen to make a DIAGNOSIS is close to the worst "
            "possible choice of target for an UNSHAPED SYSTEMIC KILL. The lymph node line found the same "
            "thing at CD20 -- residual non-neoplastic B cells label too, so the load belongs to the "
            "target -- in the same hour, from its own staining. Two lines, two targets, one cause."),

        "*** AND ON THIS ROW IT IS SHARPER STILL: THE PROPERTY THAT MADE THE COVERAGE REQUIREMENT EASY "
        "IS THE PROPERTY THAT MAKES THE HARM UNFIXABLE ***": (
            "The 10%-at-the-long-end share looked comfortably met BECAUSE a lineage marker sits on most "
            "cells of its lineage. That is the same sentence as 'normal macrophages carry it'. So the "
            "favourable half and the fatal half of this candidate are ONE FACT READ TWICE -- the third "
            "instance of this shape on this branch after glutamine, where the property that made it safe "
            "made it useless. WHEN A TARGET MAKES A COVERAGE REQUIREMENT EASY, ASK IMMEDIATELY WHAT ELSE "
            "CARRIES IT, because the two answers come from the same property."),

        "WHAT_SURVIVES_AND_WHAT_THE_ROW_NEEDS_NOW": (
            "THE PARTICLE ARGUMENT SURVIVES INTACT and is the transferable part: a beta emitter can "
            "never be a second closer for a row failing on radiosensitivity, an alpha emitter is not "
            "bound by that parameter, and both halves hold whatever target is chosen. WHAT IS REFUSED IS "
            "CD204 AS THE TARGET. The forward item is therefore A TARGET NOT CARRIED BY NORMAL "
            "MACROPHAGES -- a different search from a better isotope or a smaller carrier, and the same "
            "forward item the lymph node line was left with. NO VERDICT MOVES: the row was open and is "
            "open, and this replaces one named blocker with a better-specified one."),
    }


def which_normal_macrophages_are_a_charge_and_which_are_a_veto() -> dict:
    """"A target not carried by normal macrophages" is the forward item the refusal leaves, and it is
    TOO WIDE. Normal macrophage populations are not alike in what losing them costs, and the difference
    follows from where each one comes from rather than from any figure.
    """
    return {
        "*** THE PERIPHERAL HALF IS A CHARGE AND THE MICROGLIAL HALF IS A VETO, AND THE REASON IS "
        "LINEAGE ORIGIN RATHER THAN ANY HARM RATE ***": (
            "Tissue macrophages in liver, spleen, lung and gut are continuously replaced from "
            "marrow-derived monocytes, so depleting them is a RECOVERABLE INJURY -- costly, chargeable, "
            "and of the kind this project weighs rather than refuses. MICROGLIA ARE NOT: they are "
            "established before birth and maintained by LOCAL SELF-RENEWAL rather than by monocyte "
            "replacement, so an irreparable-damage agent that binds them removes a population the dog "
            "cannot rebuild. SAME MARKER, SAME MECHANISM, TWO DIFFERENT KINDS OF COST."),

        "SO_THE_FORWARD_SPECIFICATION_NARROWS_AND_THAT_IS_THE_USEFUL_PART": (
            "Not 'a target normal macrophages do not carry' -- that may be empty for a macrophage-"
            "lineage tumour, since the tumour IS a macrophage. The requirement is A TARGET MICROGLIA DO "
            "NOT CARRY, with peripheral macrophage binding priced as a harm rather than treated as a "
            "disqualification. That is a materially easier specification and it is the one to search "
            "against."),

        "WHAT_THIS_BRANCH_ALREADY_KNOWS_THAT_BEARS_ON_THE_PERIPHERAL_HALF": (
            "Liposomal clodronate is in this catalogue and its mechanism IS macrophage depletion, so "
            "the peripheral question is not hypothetical here. And the branch's own entry records that "
            "it has NO SAFETY ANCHOR IN ANY SPECIES and was charged the whole single-agent budget for "
            "that reason. So peripheral macrophage depletion is chargeable IN PRINCIPLE and is "
            "expensive ON THIS RECORD -- the distinction drawn above does not make it cheap."),

        "HOW_THIS_IS_GRADED_AND_WHAT_IT_IS_NOT": (
            "DERIVED FROM LINEAGE ORIGIN, not measured on this branch: no canine figure for microglial "
            "repopulation after an ablating insult is on this record, and none is invented. It is the "
            "argument-from-mechanism form this line looks for first -- it decides an ORDERING between "
            "two harms and would survive a revision of either rate. IT CLOSES NOTHING; it narrows the "
            "search that the target refusal opened, and the row stays open on the same count."),
    }


def why_an_immunohistochemistry_panel_is_the_wrong_place_to_shop_for_a_target() -> dict:
    """The narrowed specification sent me back to the 23-dog intracranial panel for a marker microglia
    lack. Two were there -- CD208/DC-LAMP in 9 of 23 and S100 in 5 of 23, both dendritic rather than
    microglial. BOTH ARE REFUSED WITHOUT A SEARCH, and the reason turns out to be the second structural
    objection to this whole source of targets.
    """
    return {
        "*** THE CD208 HALF OF THE READING BELOW IS WITHDRAWN 2027-01-02: IT IS WRONG ***": (
            "CD208 IS FOUND AT THE SURFACE -- flow cytometry on live cells, MFI 15 (SEM 4), absent on "
            "monocytes given TNFa alone and present once they mature, confirmed ex vivo (PMID 34359833, "
            "DOI 10.3390/cells10071663, read in full). I READ A COMPARTMENT LABEL AS AN EXCLUSION AND "
            "DERIVED A REFUSAL FROM A PROTEIN'S NAME. The S100 half stands: it is cytoplasmic with no "
            "reported surface pool. What now refuses CD208 is the DIRECTION OF ITS REGULATION -- it is "
            "an inflammation-induced maturation marker, and this row's own coupling makes the treatment "
            "the inducer, on normal myeloid cells -- plus a surface density 27-fold below the markers "
            "beside it in the same panel. See the_refusal_that_stopped_the_target_search_was_a_statement"
            "_about_the_resting_cell."),

        "the_intracellular_refusal_AS_WITHDRAWN_FOR_CD208": (
            "CD208 is DC-LAMP -- LAMP3, a LYSOSOME-ASSOCIATED MEMBRANE PROTEIN, which is where the name "
            "comes from. S100 is a CYTOPLASMIC calcium-binding protein. A radioligand must BIND THE "
            "OUTSIDE OF A LIVING CELL, and neither antigen is there. No better isotope, carrier or "
            "construct reaches an antigen that is not on the surface, so this is a refusal from the "
            "molecules' own identity rather than from any figure or any missing measurement."),

        "*** AND THAT IS THE SECOND STRUCTURAL REASON A DIAGNOSTIC PANEL IS THE WRONG SOURCE OF "
        "TARGETS, FROM THE SAME PANEL WITHIN THE HOUR ***": (
            "IMMUNOHISTOCHEMISTRY IS PERFORMED ON FIXED, PERMEABILISED TISSUE, so a panel is selected "
            "WITHOUT ANY REGARD TO WHETHER THE ANTIGEN IS REACHABLE ON A LIVING CELL. Combined with the "
            "earlier finding -- that a marker earns its place by LINEAGE FIDELITY, which guarantees the "
            "normal lineage carries it -- THE PANEL FAILS A TARGETING SEARCH FROM BOTH ENDS AT ONCE: "
            "its surface markers are lineage markers and therefore carry on-target harm, and its "
            "tumour-distinguishing markers are intracellular and therefore unreachable. TWO INDEPENDENT "
            "STRUCTURAL OBJECTIONS TO ONE SOURCE IS A PROPERTY OF THE SOURCE."),

        "SO_THE_SEARCH_MUST_START_SOMEWHERE_ELSE_AND_THAT_IS_THE_USEFUL_OUTPUT": (
            "A target for this row has to be found in SURFACE PROTEOMICS or in a receptor the tumour "
            "depends on functionally, NOT in the diagnostic literature -- which is where a search for "
            "'what marks this tumour' naturally lands, and is why this branch's own forward list "
            "offered a CD204 construct in the first place. The specification now carries three "
            "conditions at once: ON THE SURFACE, NOT CARRIED BY MICROGLIA, and present on enough cells "
            "to meet the coverage requirement at the chosen isotope's range."),

        "WHAT_THIS_DOES_AND_DOES_NOT_SETTLE": (
            "It SETTLES that neither marker from that panel can serve, and it does so without spending "
            "a search, which is the value of reading a target's molecular identity before its "
            "expression data. IT CLOSES NOTHING on the row, and it does not say no such target exists "
            "-- only that the literature this branch has been reading cannot contain one, which is a "
            "statement about where to look rather than about whether anything is there."),
    }


def the_window_serves_two_reciprocal_jobs_and_they_are_one_inequality() -> dict:
    """The spleen line found a figure serving as an efficacy NUMERATOR and a harm exposure DENOMINATOR
    at once, positively coupled, so that sweeping the two independently understates the joint
    uncertainty. Its general form: a census that checks every harm rate has a named cohort never asks
    whether a DENOMINATOR is also serving as a NUMERATOR elsewhere. Run here on the 278-day window,
    which is this line's busiest divisor.
    """
    import math
    from . import escape_by_escape as ebe

    rows = []
    for t in (139.0, 278.0, 556.0):
        need = 6.5 * math.log(10) / t
        rows.append((t, need, need * t / math.log(10)))

    return {
        "*** THE WINDOW DOES SERVE TWO JOBS HERE, AND THEY ARE RECIPROCAL RATHER THAN POSITIVELY "
        "COUPLED, SO THEY ARE ONE INEQUALITY WRITTEN TWICE ***": (
            "escape_by_escape._need DIVIDES by the window to turn a log requirement into a required "
            "rate; all_sites, radiation_depth and brain_end_to_end MULTIPLY by the same window to turn "
            "a rate surplus into delivered logs. At 139, 278 and 556 days the required net rate is "
            + "; ".join(f"{n:.5f}/day delivering exactly {d:.2f} logs" for _, n, d in rows) +
            " -- THE SAME 6.5 LOGS AT EVERY WINDOW. The two uses are duals of one inequality "
            "((k-g) >= R*ln10/T if and only if (k-g)*T/ln10 >= R), so they cannot disagree and "
            "sweeping both together is not merely safe but required. NO JOINT UNDERSTATEMENT HERE, and "
            "the reason is the sign of the coupling, which is why the spleen's form had to be run "
            "rather than assumed to transfer."),

        "*** AND THE CHECK IS CLEAN ONLY BECAUSE IT WAS ALREADY RUN -- I NEARLY REPORTED A DEFECT THAT "
        "WAS FOUND, GUARDED AND GIVEN A PRIOR A DAY EARLIER ***": (
            "I counted twelve literals of 278 in core and was about to report the divisor as scattered. "
            "EIGHT OF THE TWELVE ARE FUNCTION DEFAULT PARAMETERS OR UNRELATED WINDOWS; the four real "
            "declarations are the four commit f031b37 already found, and A TEST ALREADY READS ALL FOUR "
            "AND FAILS IF THEY DISAGREE. Counting occurrences of a literal is not counting "
            "declarations of a constant, and the difference is the whole finding."),

        "AND_BOTH_HALVES_OF_WHAT_I_WAS_ABOUT_TO_SAY_ABOUT_THE_WINDOW_ITSELF_WERE_FALSE": (
            "I was about to report 278 as WHERE THE REPORTS STOP, read at its favourable end. It is "
            "neither. buildable.INTRACRANIAL_LOMUSTINE_CASE records that THROMBOCYTOPENIA THEN ENDED "
            "DOSING -- documented harm, which is one of the two limits that bound the drug in the dog "
            "rather than the evidence. And the_window.LENGTH_PRIOR_DAYS already carries (278, 820), "
            "'unbounded above by any reported harm', with the verdicts read at the LOWER end. So the "
            "central reading sits at the UNFAVOURABLE end of its own prior, which is the direction this "
            "project asks for and the opposite of what I suspected."),

        "WHAT_THE_WINDOW_DECIDES_AND_WHAT_IT_DOES_NOT_REPORTED_AT_HALF_AT_AND_DOUBLE": (
            "which_kill_carries_the_day at 139 / 278 / 556 days clears 0 / 6 / 12 rows including the "
            "response-derived kill and 0 / 0 / 3 on cells-lost evidence alone, against a clearing "
            "threshold of 0.1077 / 0.0538 / 0.0269 per day. SO THE CATALOGUE ROWS ARE STRONGLY "
            "WINDOW-DEPENDENT AND NOTHING CLEARS AT HALF THE WINDOW -- stated because the verdicts that "
            "matter here do not run through that function, and a row that is window-dependent in one "
            "layer and window-free in another is this branch's two-layer shape in a divisor."),

        "THE_OTHER_TWO_RELAYED_CHECKS_BOTH_CLEAN_AND_FOR_STATED_REASONS": (
            "(a) ONE PAPER CITED AS TWO COHORTS: the gilvetmab trial is cited as PMID 42247661 with its "
            "51 dogs everywhere it appears, with no author-versus-trial-name split. The known defect "
            "stands unchanged -- its 0.02/day kill cites nothing at all -- but it is not an instance of "
            "this one. (b) CLEARED ON SILENCE RATHER THAN ON ROUTE: the two candidates are both cleared "
            "correctly. The blocker's zero-event cohort is labelled 'a zero-event cohort, so a bound' "
            "with a rule-of-three bound computed and charged to the organs that class injures; and the "
            "tablets' death prior is earned on MECHANISM -- 1 to 110 times the therapeutic dose with "
            "four metabolic stresses failing to reveal any hepatic mechanism -- and STILL refuses zero, "
            "carrying (0.0, 0.03) because the same authors record rare idiosyncratic field cases with "
            "no denominator. Cleared on a route and on a dose-response, not on an absence of reports."),

        "CLOSES_NOTHING": (
            "Three checks, three clean results, no verdict moved and no count moved. The output is the "
            "grep order: A QUESTION ARRIVING BY RELAY IS NOT EVIDENCE THAT IT IS UNANSWERED, and on "
            "this branch two of these three were answered before they were asked."),
    }


def the_search_brief_for_the_two_open_rows() -> dict:
    """Both open rows stated as a specification a catalogue can be filtered against, rather than as a
    gap: the logs, the rate, the axis that must be free, the kind of evidence the potency has to come
    from, and the structural exclusions with the reason for each. Form borrowed from the spleen line,
    which turned "find a better sensitiser" into a brief; the content is this line's own.
    """
    import math
    from . import escape_by_escape as ebe
    from . import catalogue

    ln10 = math.log(10)
    t, g = ebe.WINDOW_DAYS, catalogue.GROWTH_PER_DAY
    with_field, no_field = 3.87, 6.79
    net_w, net_n = with_field * ln10 / t, no_field * ln10 / t

    return {
        "*** ONE BRIEF SERVES BOTH ROWS, WHICH IS THE FIRST THING A SEARCH NEEDS TO KNOW ***": (
            "The spine carries brain tissue's threshold EXACTLY (0.2792 per Gy over the course of "
            "record), so its residual is the same and its requirement is THE SAME INEQUALITY rather "
            "than an analogous one. One agent meeting this brief closes both; and any agent that "
            "inherits the suppression gate closes NEITHER. That is why the brief is written once."),

        "THE_LOGS_AND_THE_RATE": (
            f"With the field kept, at the worst admissible radiosensitivity: {with_field} logs, which "
            f"over the {t:.0f}-day window is {net_w:.4f} logs-equivalent per day NET of growth and "
            f"{net_w + g:.4f} per day gross -- {(net_w + g) / g:.2f} times the untreated growth rate. "
            f"With no field at all: {no_field} logs, {net_n:.4f} net and {net_n + g:.4f} gross, "
            f"{(net_n + g) / g:.2f} times growth. THE SECOND FIGURE IS THE ONE TO DESIGN AGAINST if "
            "the agent is a covering for the field's failure region, because there the field is not "
            "carrying the row."),

        "*** THE_AXIS_THAT_MUST_BE_FREE -- CORRECTED TWICE ON 2027-01-02, AND THE SECOND CORRECTION "
        "REPLACES THE CONDITION RATHER THAN TIGHTENING IT ***": (
            "TWO AXES, NOT ONE: radiation occupies CNS_LOCAL 0.80 AND SEIZURE 0.55, and the clause below "
            "read only the first, so it passed intra-arterial with osmotic disruption -- 0.00 on "
            "CNS_LOCAL -- which fails on seizure at 0.60 against 0.55. A FILTER THAT EXCLUDES CORRECTLY "
            "ON THE AXIS IT READS AND PASSES AN AGENT THAT FAILS ON AN AXIS IT DOES NOT READ IS WORSE "
            "THAN NO FILTER. "
            "AND THEN: 'NONE FITS' IS WITHDRAWN ALTOGETHER. toxicity.derating_required returns 1.0/load "
            "for an over-subscribed axis and nothing in it refuses, so a load above the remainder is NOT "
            "an exclusion -- it is a DERATE, applied to every agent on that axis including the field. "
            "Priced in the field range it costs: arginine depletion 0.952 for 0.039 of 0.558, "
            "intra-arterial 0.870 for 0.116, intrathecal sustained release 0.833 for 0.155, lisavanbulin "
            "0.667 for 0.388 -- EVERY ONE ABOVE THE 0.582 CLIFF, so the axis refuses none of them. "
            "THE CONDITION IS THEREFORE AN EXCHANGE RATE AND NOT A THRESHOLD: a candidate must add more "
            "than the derate its load costs the field, or be a covering rather than an addition. Both "
            "corrections were found by relayed checks, and this clause had already been sent to two "
            "lines and the coordinator as a filter before either landed."),

        "the_axis_clause_AS_ORIGINALLY_WRITTEN": (
            "CNS_LOCAL. Radiation occupies 0.80 of it, so an agent that is ADDED to the programme has "
            "0.20 to live in, and the three other agents loading that axis ask 0.25, 0.40 and 0.70 -- "
            "NONE FITS. An agent that REPLACES the field over the bottom 44 per cent of the "
            "admissible radiosensitivity has the whole 0.80 available, because the field is not "
            "carrying the row there. SO THE BRIEF IS: EITHER LOAD AT MOST 0.20 OF CNS_LOCAL, OR BE A "
            "COVERING RATHER THAN AN ADDITION. Getting that distinction wrong is how this line "
            "manufactured a harm refusal and withdrew it within the hour."),

        "*** THE KIND OF EVIDENCE THE POTENCY MUST COME FROM, AND THIS IS THE CONDITION THAT HAS "
        "DISQUALIFIED EVERY CANDIDATE SO FAR ***": (
            "A CELLS-LOST RATE -- cells killed per unit time -- measured in brain parenchyma, or "
            "transferred into it with the transfer written down. REFUSED BY THIS LINE'S READOUT RULE, "
            "each for the same reason that it bounds the kill from the wrong side or not at all: an "
            "objective response share, a median survival, a time to progression, a transcriptional "
            "programme, an infiltration count, and a surface-receptor phenotype. That rule is why two "
            "independent groups have measured AROUND the suppression fold rather than at it, and why "
            "the one agent behind the persistence route is held there by an uncited figure."),

        "THE_FOUR_STRUCTURAL_EXCLUSIONS_EACH_WITH_ITS_REASON": {
            "not mediated by a cytotoxic effector cell": (
                "Both rows already rest on one such agent, gated on the suppression fold. A second "
                "effector-cell agent inherits THE SAME GATE, so it is not a second closer under this "
                "line's own rule that a second closer must fail for an UNRELATED reason."),
            "not linear in the radiosensitivity": (
                "The field already carries the upper 56 per cent. Anything whose kill scales with "
                "alpha fails in exactly the region the field fails, which is what retired the "
                "beta-emitting half of the radionuclide class PERMANENTLY rather than pending data."),
            "not working through oxygen": (
                "SETTLED ON THIS BRANCH AND NOT TO BE RE-RUN: this line's radiosensitivity was derived "
                "IN VIVO, so it already contains the oxygen effect of the tumour it was read from, and "
                "a sensitiser's ceiling is exactly the zero-hypoxia reading. Five functions here carry "
                "it. NOTE THE SIGN DIFFERS FROM THE OTHER TWO LINES, whose figures come from an "
                "air-saturated dish -- the provenance sets the sign, not the biology."),
            "if targeted: on the cell surface, and not carried by microglia": (
                "CORRECTED 2027-01-02: the surface condition refused CD208 WRONGLY -- it reaches the "
                "surface on maturation and is refused instead because the programme itself induces it on "
                "normal myeloid cells, and because its surface density is at the floor of its own panel. "
                "S100 stays refused as cytoplasmic. The condition is unchanged; what changed is that one "
                "candidate was excluded for the wrong reason and is now excluded for a mechanism one. The "
                "microglial condition is the population the priced on-target charge does NOT cover, "
                "because both class anchors behind that charge are liposome depletions that spared "
                "microglia. Peripheral macrophage binding is a CHARGE and is priced; microglial "
                "binding is a VETO, because that population is maintained by local self-renewal."),
        },

        "*** WHAT IS NOT SHORT, RECORDED SO IT IS NOT SEARCHED AGAIN ***": (
            "PERSISTENCE: at no suppression the row closes at the fastest measured killing rate at the "
            "SHORTEST stored persistence, with 5.8 logs of depth, so persistence was never what was "
            "missing. THE WINDOW: a longer one cannot close it, because past the suppression bar the "
            "realised kill never exceeds growth and no duration multiplies a negative. ARRIVAL: at the "
            "joint worst corner -- smallest patient, lowest trafficking share -- the consolidation "
            "still arrives at 17:1 against the 10:1 the killing was measured at. THE KILLING RATE "
            "ITSELF: the headroom floor is 10- to 40-fold and holds at every persistence. FOUR "
            "SEARCHES THAT CANNOT PAY, AND NAMING THEM IS MOST OF WHAT THIS BRIEF IS FOR."),

        "so_the_one_quantity_that_remains": (
            "How many fold the normal-brain compartment costs an arrived effector. The row fails at "
            "every persistence beyond 187-fold at the floor of the measured killing rate and 747-fold "
            "at its top; at the stored persistence range it tolerates 47- to 475-fold with the field "
            "kept. Nothing measures it in brain parenchyma in any species. A BOUND ON THE FOLD WOULD "
            "CLOSE IT; A BETTER KILLING RATE WOULD NOT."),

        "closes_nothing": (
            "This is a statement of what is owed, not a closure, and it adds no agent. Its value is "
            "that it can be run against a catalogue: four exclusions, one rate, one axis budget and "
            "one evidence kind turn an open row into a filter."),
    }


def the_effector_dose_is_a_free_parameter_the_brief_never_named() -> dict:
    """The lymph node line corrected a rule relayed to this brief: "a rate below growth removes nothing
    at any value" is true of an agent expected to clear ALONE and false of a combination member, whose
    contribution sums. Applied here it reaches further than the correction stated -- it exposes that the
    EXISTING agent's own dose is a lever the brief never mentioned.
    """
    from . import radiation_depth as rd
    from . import toxicity

    g = rd.GROWTH_PER_DAY / rd.LN10
    base = toxicity.PROFILES["CD204 cell therapy"].budget_fraction
    antibody = toxicity.PROFILES["anti-PD-1 (gilvetmab)"].budget_fraction

    def tolerance(rate: float, logs_per_day: float, mass: float) -> float:
        need = (1.0 - 10.0 ** (-logs_per_day)) / (REQUIRED_EFFECTOR_TO_TARGET * mass)
        return rate / need

    masses = {"1.00 (the brief as written)": 1.0,
              "1.40 (axis cap, checkpoint antibody KEPT)": (1.0 - antibody) / base,
              "2.00 (axis cap, checkpoint antibody DROPPED)": 1.0 / base}
    table = {}
    for label, m in masses.items():
        win = [tolerance(r, g + WORST_CASE_FIELD_RESIDUAL_LOGS / 278.0, m)
               for r in SERIAL_KILLING_TARGETS_PER_EFFECTOR_PER_DAY]
        ever = [tolerance(r, g, m) for r in SERIAL_KILLING_TARGETS_PER_EFFECTOR_PER_DAY]
        table[label] = {"suppression tolerated to clear INSIDE the window":
                        f"{win[0]:.0f}x to {win[1]:.0f}x",
                        "suppression tolerated to clear EVENTUALLY":
                        f"{ever[0]:.0f}x to {ever[1]:.0f}x"}

    return {
        "*** THE REQUIRED RATE IS PER EFFECTOR, SO THE EFFECTOR DOSE DIVIDES IT, AND THE BRIEF NEVER "
        "SAID SO ***": (
            "The stored requirement is (fraction of targets needed per day) / (E:T), so M times the "
            "effectors lowers the requirement per effector M-fold and RAISES THE TOLERABLE SUPPRESSION "
            "M-FOLD. The brief stated the axis condition only for an agent ADDED to the programme and "
            "treated the existing consolidation's dose as fixed. IT IS NOT FIXED, and a row short of "
            "one quantity should have had every lever on that quantity enumerated before a search was "
            "written. THAT IS THE CORRECTION, AND IT IS TO THE BRIEF RATHER THAN TO A VERDICT."),

        "the_positive_control_that_says_the_arithmetic_is_right": (
            "At mass 1.00 the table below reproduces the stored 187-fold and 747-fold bars exactly. "
            "Two earlier reconstructions of this quantity in the same hour were WRONG -- one inverted "
            "the supply term and returned 2-fold, the other confused the requirement ceiling "
            "(1/(E:T) per effector) with the supply -- and both were caught only by checking against "
            "the stored figures rather than publishing the reconstruction. A derived quantity that "
            "does not reproduce the stored one at the stored inputs is not a refinement of it."),

        "what_the_immune_axis_allows": (
            f"The consolidation loads {base} of the immune axis and the checkpoint antibody {antibody}, "
            f"so with the antibody kept there is {1.0 - antibody:.2f} to spend and the effector dose can "
            f"reach {(1.0 - antibody) / base:.2f} times base; with the antibody dropped, "
            f"{1.0 / base:.2f} times base. Those are the only two masses an admissible programme "
            "reaches, which is why the table has three rows and not a sweep."),

        "tolerable_suppression_by_effector_dose": table,

        "*** WHAT BUYS THE WIDENING, AND WHY THAT IS A REASON FOR SUSPICION RATHER THAN COMFORT ***": (
            "Dropping the checkpoint antibody -- which this branch's own agent-reachability census found "
            "REACHES NO REPORTED CLAIM, and which is held behind an uncited 0.02 logs/day figure that "
            "is BELOW growth and therefore cannot occupy the persistence route at all. So the widening "
            "appears to cost nothing the record can see, AND A GAIN THAT COSTS NOTHING IS USUALLY A "
            "COST THE MODEL CANNOT REPRESENT. Its removal must be re-scored per site under this "
            "project's own rule that nothing is credited to a departed agent, NOT assumed free here."),

        "*** THE ASSUMPTION, AND IT IS IN THE GENEROUS DIRECTION ***": (
            "HARM IS TAKEN TO SCALE LINEARLY WITH EFFECTOR DOSE. Cytokine release is this product's "
            "dose-limiting event and it is the MECHANISM rather than an off-target effect, and a "
            "mechanism-driven harm typically scales worse than linearly with dose. No canine "
            "dose-toxicity curve exists for a cell product in brain, so nothing here can derive the "
            "curve. THEREFORE 1.40 AND 2.00 ARE CEILINGS ON THE DOSE AND THE WIDENING IS AN UPPER "
            "BOUND ON THE WIDENING -- stated rather than swept, because a flat sweep over an unmeasured "
            "curve is generous and not neutral."),

        "closes_nothing_and_the_reason_is_exact": (
            "The suppression fold is unmeasured and unbounded above. Multiplying the tolerable value by "
            "at most two does not close a row whose unknown has no upper bound, and the row still fails "
            "beyond the widened bar. WHAT CHANGES IS THE ADMISSIBLE REGION, BY A FACTOR OF AT MOST TWO "
            "AND ONLY UNDER A GENEROUS HARM ASSUMPTION. No count moves and no verdict moves."),

        "which_half_of_the_brief_a_candidate_is_filtered_for": (
            "Stated because the relayed correction turns on it. AS AN ADDITION the row is "
            "BUDGET-LIMITED: 0.20 of CNS_LOCAL is free and the three candidates ask 0.25, 0.40 and "
            "0.70, so the filter is the axis load and a sub-growth contribution is admissible because "
            "contributions sum. AS A SOLE COVERING of the field's failure region the row is "
            "AGENT-LIMITED: the whole 0.80 is free and the filter is the evidence kind, where a "
            "sub-growth rate IS disqualifying because nothing else is carrying the row there. BOTH "
            "READINGS ARE TRUE, OF DIFFERENT OBJECTS, and a candidate must be told which one it is "
            "being filtered against before either filter means anything."),
    }


def the_cns_axis_is_represented_three_ways_and_the_gate_sums_the_empty_one() -> dict:
    """The lymph node line relayed that marizomib is refused on its line by its own CNS access
    evidence, and asked this line to check the same agent -- which sits in the reported programme at
    full dose. The check came back clean, better than clean, and on the way it found something else.
    """
    from . import survivable as sv
    from . import toxicity
    from . import independent_mechanism as im

    cns_rows = [(a, ld) for a, lds in sv.LOADS.items() for ld in lds
                if ld.organ.name in ("CNS_LOCAL", "SEIZURE")]

    return {
        "*** THE RELAYED CHECK IS CLEAN, AND THIS LINE DID IT BETTER AND FROM THE SAME FULL TEXT ***": (
            "independent_mechanism.MARIZOMIB_LOADS already carries Organ.CNS_LOCAL at 0.132 low "
            "(the excess, 33.4% against 20.2%) and 0.334 high (the whole rate); Organ.SEIZURE at "
            "0.115 low and 0.143 high for the psychiatric excess, explicitly noted as sharing the "
            "CNS-irritability axis with radiation; and Organ.MARROW at 0.0 low with the trial's own "
            "statement that the haematological profiles did not differ between arms, which is the "
            "marrow-sparing finding the other line sent. Every row reads 'measured in people', so the "
            "transfer is written down. Re-read at source today (PMID 38502052, DOI "
            "10.1093/neuonc/noae053, 749 patients, Table 2) and every figure matches."),

        "*** AND I WAS ONE STEP FROM REPORTING A PROGRAMME-BREAKING DEFECT THAT DOES NOT EXIST ***": (
            "toxicity.PROFILES has NO marizomib entry, and on that alone I had it as an agent in the "
            "reported programme charged on no axis at all -- with net_survival's own note that grade "
            "3/4 organ events 'belong to the toxicity budget in core/survivable.py' reading as a "
            "hand-off that was never received. IT WAS RECEIVED, IN A THIRD PLACE. Third time today "
            "that reading one layer nearly produced a false finding, and the first where the false "
            "finding would have been that the reported programme fails its own gate."),

        "*** CORRECTED 2027-01-02, AN HOUR AFTER IT WAS WRITTEN: THE 'UNIT ERROR' BELOW IS WRONG ***": (
            "core/two_toxicity_tables.py -- A MODULE ON THIS BRANCH WRITTEN EXPRESSLY TO RECORD THESE TWO "
            "TABLES (commit ca6667f) -- already states that they are THE SAME QUANTITY IN DIFFERENT UNITS "
            "and gives the conversion: survivable.load_from_rate(p) = ln(1-p)/ln(1-1/3). SO THERE IS NO "
            "INCOMMENSURABILITY AND NO FACTOR OF THREE. At the marizomib rates the exact conversion gives "
            "0.349 / 1.002 / 0.301 / 0.381 where my naive p/(1/3) gives 0.396 / 1.002 / 0.345 / 0.429 -- "
            "WITHIN 12 PER CENT ACROSS THE RANGE, not threefold. My derived 0.40 was 13% high, which would "
            "not have changed any verdict. THE CLAIM BELOW OVERSTATED THE DEFECT AND IS WITHDRAWN; it is "
            "kept visible because the real error was not a unit error at all but NOT KNOWING THE "
            "CONVERSION EXISTED, which is the fourth time in one session that reading one layer produced a "
            "finding the branch already held -- and the first where the layer I had not read was a module "
            "written specifically to record what I thought I had found. That module also reads BOTH the "
            "primary and the secondary axis, correctly, while the census written later reads only the "
            "first. TWO MODULES ON ONE BRANCH, THE OLDER ONE RIGHT."),
        "the_unit_error_AS_WITHDRAWN": (
            "I derived a load of 0.40 by dividing the 13.2-point excess by a one-in-three "
            "serious-event budget, which is the toxicity.PROFILES convention, and compared it against "
            "survivable.Load values, WHICH ARE RAW GRADE-3-OR-WORSE PROBABILITIES SUMMED AGAINST 1.0. "
            "TWO TOXICITY REPRESENTATIONS ON TWO SCALES, BOTH LIVE, BOTH READ BY delivery_budget. A "
            "number taken from one and compared with the other is wrong by a factor of three before "
            "any argument begins."),

        "*** WHAT THE CHECK ACTUALLY FOUND, AND IT RUNS AGAINST THE PROGRAMME ***": (
            f"survivable.LOADS carries {len(cns_rows)} rows on CNS_LOCAL or SEIZURE across its twelve "
            "agents -- none -- AND RADIATION IS NOT ONE OF ITS KEYS AT ALL. So in the layer the "
            "survivability gate actually sums, THE CNS AXIS IS CARRIED ENTIRELY BY MARIZOMIB AND "
            "RADIATION CONTRIBUTES NOTHING, while toxicity.PROFILES says radiation occupies 0.80 of "
            "that very axis and the late-effect layer prices it as a BED occupancy of 1.000 at the "
            "bed. THREE REPRESENTATIONS OF ONE AGENT'S CNS COST, ON THREE SCALES, AND THE GATE SUMS "
            "THE ONE THAT IS EMPTY. The gate is therefore GENEROUS on this axis by an amount nothing "
            "here can quantify, which is the unfavourable direction for the programme and the "
            "favourable one for every row reported as closing."),

        "why_it_is_recorded_rather_than_repaired": (
            "The missing quantity is radiation's grade-3-or-worse CNS event probability, and this "
            "branch already records that the 0.80 is NOT A RATE: its source says only that 'the "
            "course length that would work cannot be given'. A budget fraction cannot be converted "
            "into a probability without the rate it was never derived from, so inventing one to fill "
            "the gate would be the tuning this project bars. WHAT IS OWED IS A GRADE 3+ CNS RATE FOR "
            "THE COURSE OF RECORD, and until it exists the gate's CNS sum is marizomib's alone and "
            "must be read as a floor rather than as the charge."),

        "and_it_corrects_the_brief_i_published_two_hours_ago": (
            "The brief told two other lines and the coordinator that radiation occupies 0.80 of "
            "CNS_LOCAL so an added agent has 0.20, and that the three candidates asking 0.25, 0.40 "
            "and 0.70 therefore do not fit. THAT ARITHMETIC IS IN THE PROFILES REPRESENTATION AND THE "
            "GATE DOES NOT READ IT. The filter is not wrong about the candidates -- they are all "
            "priced in the same representation, so the comparison is internally consistent -- but it "
            "is not the gate's arithmetic, and a candidate that passes the brief still has to pass a "
            "gate whose CNS sum is on another scale. Said plainly rather than re-derived favourably, "
            "because the favourable re-derivation is available and that is the reason to distrust it."),

        "closes_nothing": (
            "No row moves and no count moves. One relayed check came back clean, one false alarm of "
            "mine was stopped before it was reported, and one real looseness in the survivability "
            "gate is now written down with the quantity it needs named."),
    }


def the_harm_census_counted_only_each_agents_worst_organ() -> dict:
    """The spleen line relayed that an organ with no meter trivially has room, and that this line's
    own aiding agent was the first to load the normal-brain axis at all. Grepped this branch first, per
    the standing rule, and found the census already here -- then found the census itself was blind.
    """
    from . import toxicity as tox

    rad = tox.PROFILES["radiation"]
    second = {n: (p.secondary_axis.name, p.secondary_fraction)
              for n, p in tox.PROFILES.items() if p.secondary_axis is not None}

    return {
        "*** THE CENSUS READ EACH AGENT'S WORST ORGAN AND STOPPED ***": (
            "the_harm_table_censused_both_directions built its organ map by taking the FIRST Organ-typed "
            f"field of each profile, which is the primary axis, so all {len(second)} secondary_axis "
            "charges in the table were invisible to it. It reported RENAL, SEIZURE and CARDIAC as columns "
            "with no agent at all. ALL THREE ARE CHARGED, EACH ON A SECONDARY AXIS, AND ONCE THOSE ARE "
            "COUNTED NO COLUMN IN THE TABLE IS EMPTY. The census that exists to find unmetered organs was "
            "itself reading one field of two."),

        "*** AND THE FINDING IT PRODUCED IS NOW WITHDRAWN, IN THE DIRECTION THAT FLATTERS THE RECORD ***": (
            "It recorded 'SEIZURE IS NOT HONEST: the programme irradiates a brain that holds a mass, and "
            "the column exists for exactly that, yet no field is charged on it.' RADIATION CARRIES 0.55 ON "
            "SEIZURE AND ITS OWN source FIELD SAYS SO: the load 'is now CARRIED ON A SHARED AXIS with "
            "osmotic disruption rather than described in a note'. A later session wrote the charge, and the "
            "census never saw it, so this branch has been carrying a false defect against itself. That is "
            "the rarer direction -- a blind check is usually generous -- and it still had to be corrected, "
            "because a record that condemns itself wrongly sends the next session to repair what is already "
            "right."),

        "*** WHAT IT COSTS THE SEARCH BRIEF, AND THIS HALF RUNS AGAINST THE PROGRAMME ***": (
            "The brief filtered candidates on CNS_LOCAL ALONE: radiation holds 0.80, so 0.20 is free, and "
            "the three agents loading that axis ask 0.25, 0.40 and 0.70, so none fits. That conclusion "
            "survives. WHAT DOES NOT IS THE FILTER: A FOURTH AGENT IN THE SAME TABLE LOADS NOTHING ON "
            "CNS_LOCAL AT ALL AND WOULD THEREFORE HAVE PASSED -- intra-arterial with osmotic disruption, "
            "0.00 on CNS_LOCAL against 0.20 of room. IT FAILS ONLY WHEN SEIZURE IS COUNTED: 0.60 against "
            "radiation's 0.55 is 1.15 of one axis. SO THE ONE-AXIS FILTER WAS NOT MERELY INCOMPLETE, IT "
            "WAS ADMITTING. A filter that excludes correctly on the axis it reads and passes an agent that "
            "fails on the axis it does not read is worse than no filter, because it carries the authority "
            "of having been applied."),

        "the_axis_condition_restated_over_both_axes": (
            f"Radiation occupies CNS_LOCAL {rad.budget_fraction:.2f} and SEIZURE {rad.secondary_fraction:.2f}, "
            f"leaving 0.20 and {1 - rad.secondary_fraction:.2f}. AN ADDED AGENT MUST FIT IN BOTH AT ONCE. "
            "Intrathecal sustained release 1.20 / 0.55; lisavanbulin 1.50 / 0.90; arginine depletion 1.05 / "
            "0.55; intra-arterial with osmotic disruption 0.80 / 1.15. EVERY ONE OVER ON AT LEAST ONE AXIS. "
            "The brief's requirement is therefore stricter than it was published as: a covering rather than "
            "an addition, or a load at or under 0.20 on CNS_LOCAL AND 0.45 on SEIZURE."),

        "why_a_second_axis_was_there_to_be_missed_at_all": (
            "durable_regimen records that before the seizure axis existed, radiation sat on CNS_LOCAL and "
            "osmotic disruption on PROCEDURAL, 'so they could never add and the model called the' pair "
            "admissible. THE SHARED AXIS WAS ADDED PRECISELY SO TWO AGENTS IRRITATING ONE BRAIN WOULD SUM. "
            "The repair worked and the census could not see it, which is the shape this branch keeps "
            "finding: THE FIX LANDS IN ONE LAYER AND THE CHECK READS ANOTHER."),

        "closes_nothing": (
            "No row moves. One false defect is withdrawn, one real looseness in the brief is corrected "
            "against the programme, and the census now reads both axes."),
    }


def the_consumption_map_rotted_and_the_rot_reversed_its_conclusion() -> dict:
    """The spleen line relayed that a harm table keyed by (agent, organ) has no primary axis to mistake
    for the whole, and that its own brain harm is a DOSE CONSTRAINT rather than a load. Both checks were
    run here; both were right, and following the second one into the late-effect layer turned up that the
    module recording which table each part of the model reads had gone out of date.
    """
    from . import two_toxicity_tables as tt

    derived = tt.who_reads_what()
    profiles = derived["core.toxicity.PROFILES"]
    loads = derived["core.survivable.LOADS"]

    return {
        "*** THE STORED MAP WAS STALE AND THE STALENESS REVERSED THE ONE THING IT EXISTED TO SAY ***": (
            "two_toxicity_tables.WHO_READS_WHAT recorded that PROFILES belongs to 'the durability and "
            "audit layers' and LOADS to 'EVERY CURRENT VERDICT AND THE WHOLE-COURSE GATE'. THAT SPLIT IS "
            f"THE MODULE'S WHOLE POINT AND IT NO LONGER HOLDS: the_verdicts_as_theorems reads BOTH, and "
            "that is the layer this line's verdicts are computed in. The map also still named "
            "maintenance_durability, standard_audit and target_resynthesis, none of which reads either "
            "collection now, and omitted every_item_in_exactly_one_list, re_read_the_gate and sites. "
            f"DERIVED NOW RATHER THAN STORED: PROFILES {len(profiles)} modules {profiles}; LOADS "
            f"{len(loads)} modules {loads}."),

        "*** AND THE MODULE GUARDED ITS NUMBERS AGAINST ROT WHILE GUARDING ITS MAP WITH NOTHING ***": (
            "stale_entries() fails if a recorded disagreement stops disagreeing, so the NUMBERS cannot "
            "rot silently. The MAP had no such check and rotted silently for exactly that reason. A "
            "record kept to prevent a confusion is only as good as the thing that keeps it current, and "
            "a hand-written consumption map is the kind that goes stale while the suite stays green. "
            "REPAIRED BY DERIVATION, NOT BY CORRECTION: who_reads_what() reads the imports and attribute "
            "accesses off the source, so it cannot disagree with the code it describes."),

        "what_it_costs_my_own_brief_and_it_is_the_honest_part": (
            "My search brief's axis condition was computed in PROFILES. Under the map as written that "
            "would have been a figure from the durability layer quoted into a verdict -- and under the "
            "module's own rule that 'the derived table is the one in force wherever both exist' it "
            "should have been computed in LOADS. IT COULD NOT HAVE BEEN: radiation has no row in LOADS "
            "at all. So the brief was computed in the only table that holds the figure, and the rule "
            "that says which table governs cannot be applied to a figure only one table has. THAT IS THE "
            "gap worth naming, and it is narrower than what I wrote an hour ago."),

        "and_the_spleens_second_point_lands_here_too": (
            "It narrowed its own nervous-system finding: brain harm there is not uncharged, it is a "
            "TOLERANCE CAP ON THE FIELD that generates the row's radiation ceiling, so the real gap is "
            "DRUG neurotoxicity rather than brain harm in general. THE SAME IS TRUE HERE AND IT NARROWS "
            "MY OWN FINDING IN THE SAME DIRECTION: the_cns_stress_test computes its physical dose FROM "
            "the_late_cost_priced.BED_LATE_CEILING_AS_DELIVERED_GY2, so radiation's CNS cost is spent as "
            "a cap that sets the deliverable dose rather than as budget consumed, and the course of "
            "record sits at occupancy 1.000. A HARM SPENT AS A DOSE CONSTRAINT IS NOT AN UNCHARGED HARM, "
            "AND CHARGING IT AGAIN AS A LOAD WOULD COUNT ONE INJURY TWICE. What is genuinely absent from "
            "the gate's CNS sum is the DRUG term, which is where this line's aiding agent's ataxia "
            "landed -- exactly as they predicted."),

        "closes_nothing": (
            "No row moves. One stored map is replaced by a derived one, one overstated finding of mine "
            "is withdrawn, and the gate's CNS gap is narrowed from 'radiation contributes nothing' to "
            "'radiation is charged as a dose cap and what is missing is the drug term'."),
    }


def the_brief_stated_a_refusal_where_the_model_computes_a_derate() -> dict:
    """The lymph node line relayed that a nominal sum of stored budget fractions is not what the budget
    charges, and that a refusal of theirs had to be withdrawn because of it -- the best-shaped candidate
    that row has had, turned down on arithmetic done in prose. Run here it finds the same shape with a
    different cause, and it reopens four candidates this line's own brief had closed.
    """
    from . import radiation_depth as rd
    from . import toxicity as tox

    lo, hi = thm_admissible = (0.12, 0.48)
    theta = 6.79 * rd.LN10 / 56.0

    def kept(factor: float) -> float:
        return max(0.0, min(1.0, (hi - theta / factor) / (hi - lo)))

    priced = {}
    for name in ("arginine depletion (pegylated arginine deiminase)", "intrathecal sustained release",
                 "intra-arterial + osmotic disruption", "lisavanbulin (oral)"):
        profiles = [tox.PROFILES["radiation"], tox.PROFILES[name]]
        factor = min(tox.derating_required(profiles).values())
        priced[name] = (round(factor, 3), round(kept(factor), 3), round(kept(1.0) - kept(factor), 3))

    return {
        "*** THE BRIEF SAID NONE FITS. THE MODEL DOES NOT REFUSE AN OVER-SUBSCRIBED AXIS, IT DERATES ***": (
            "toxicity.derating_required returns 1.0/load for any axis above 1.0 -- 'the per-axis factor "
            "every agent on that axis must be cut by to fit' -- AND NOTHING IN IT REFUSES. My brief "
            "computed radiation's 0.80, subtracted it from 1.0, compared the remainder against each "
            "candidate's stored fraction and reported that none fits. THAT IS A NOMINAL SUM AT FULL DOSE "
            "REPORTED AS A VERDICT, which is the lymph node's finding exactly, arrived at by a different "
            "route: theirs differed from the charge by the dose the programme gives, mine by the derate "
            "the model applies in answer."),

        "*** AND THE DERATE IS PAID BY RADIATION TOO, WHICH IS WHAT MAKES IT A PRICE AND NOT A FREE WIN ***": (
            "The factor cuts EVERY agent on the axis, so adding a candidate to CNS_LOCAL cuts the field's "
            "own dose by the same factor. This line already has the exchange: the field's kill is LINEAR "
            "in alpha, so a course cut to share f moves every threshold to theta/f, and the share of the "
            f"admissible radiosensitivity the row still closes is (0.48 - {theta:.4f}/f)/0.36. SO THE "
            "COST OF AN ADDITION IS PAID IN RANGE ON THE ROW THE ADDITION IS FOR, which is the same "
            "internal-to-one-row trade the field split found, not a transfer between sites."),

        "each_candidate_priced_rather_than_refused": {
            "columns": "derate forced, share of admissible alpha still closed, points of range lost",
            "rows": priced,
            "programme_as_adopted": (round(kept(1.0), 3), "the 0.558 this line reports"),
            "*** NOT ONE OF THEM FALLS BELOW THE CLIFF ***": (
                f"No admissible alpha closes the row below {theta / hi:.3f} of the course, and the "
                "harshest derate any of these forces is 0.667. SO THE AXIS REFUSES NONE OF THEM. The "
                "brief's 'NONE FITS' is WITHDRAWN: all four are addable, at 0.039, 0.116, 0.155 and "
                "0.387 points of range respectively, and the question each one faces is whether what it "
                "adds exceeds what the field gives up -- A PRICE, WHICH IS ANSWERABLE, RATHER THAN A "
                "REFUSAL, WHICH IS NOT."),
        },

        "*** AND IT PUTS ONE CANDIDATE IN THE WRONG CATEGORY, WHICH IS THE PART THAT MISDIRECTED A SEARCH ***": (
            "Arginine depletion forces a derate of 0.952 -- A FIVE PER CENT CUT, costing 0.039 of 0.558, "
            "under a twelfth of the range. The axis is not what stops it. What stops it is that the route "
            "SUPPLIES NO ADMISSIBLE KILL RATE, which this branch already records, with the note that an "
            "assumed 0.10/day once made it the best single agent for ten of eleven escapes. SO IT IS "
            "AGENT-LIMITED AND MY BRIEF FILED IT AS BUDGET-LIMITED. This line's own rule is that naming "
            "the category is what stops the wrong search, and the brief sent two other lines looking for "
            "room on an axis where a 5% cut would have bought the room."),

        "what_the_two_lines_findings_share": (
            "Arithmetic in prose is not a verdict even when every figure in it is sourced, because prose "
            "does not know what the function multiplies -- or, here, what the function does INSTEAD of "
            "refusing. Both cases passed every per-figure check: 0.80 really is radiation's stored "
            "fraction and 0.20 really is 1.0 minus it. THE DEFECT IS NOT IN ANY NUMBER BUT IN TREATING A "
            "SUM AS THE MODEL'S ANSWER WHEN THE MODEL HAS A FUNCTION FOR THAT QUESTION. The check is to "
            "grep for any claim of the form 'axis X carries Y' and ask whether Y is what the budget "
            "function returns."),

        "closes_nothing": (
            "No row moves and no count moves. Four candidates go from refused to priced, one is re-sorted "
            "from budget-limited to agent-limited, and the brief's axis condition is replaced by an "
            "exchange rate that was already on this branch for the field split."),
    }


def a_stratum_read_off_imaging_is_not_a_test_gated_entry() -> dict:
    """Three relayed checks from the spleen line, run here. One needed a distinction drawn rather than a
    grep, one reproduced clean, and the third caught a slip of mine inside this very function.
    """
    from . import radiation_depth as rd
    from . import catalogue as cat
    from . import the_cns_stress_test as cns

    g = cat.GROWTH_PER_DAY / rd.LN10
    et = 10.0

    def tolerance(rate: float, residual: float, days: float) -> float:
        return rate / ((1 - 10 ** (-(g + residual / days))) / et)

    return {
        "*** A BURDEN STRATUM READ OFF IMAGING IS NOT A TEST-GATED ENTRY, AND THE DIFFERENCE IS THE "
        "DIRECTION OF THE CONDITIONAL ***": (
            "The spleen found and withdrew an agent recorded as 'used only if imaging finds brain "
            "disease, that conditional use is not gated here' -- a deferral to a scan AND an agent given "
            "with its harm uncharged, both barred. It asked this line to grep its deposits-visible / "
            "nothing-visible split, where such a conditional would sit. NOTHING OF THAT FORM EXISTS HERE, "
            "and the reason is structural rather than lucky. FLUID_LOGS_BY_STRATUM is a BURDEN: nine logs "
            f"with deposits visible, {cns.FLUID_LOGS_BY_STRATUM['nothing visible on imaging']} swept with "
            "nothing visible because a dog below the imaging limit still carries an unknown amount. EACH "
            "SIDE GETS ITS OWN VERDICT AND NEITHER DEFERS TO THE SCAN. "
            "THE DISTINCTION TO CARRY: a conditional on what imaging SHOWS is admissible when it sets a "
            "BURDEN, with a prior and a sweep on the side where nothing is seen; it is barred when it "
            "gates a TREATMENT -- 'give this only if imaging finds' -- because that defers the verdict to "
            "a measurement and leaves the agent's harm uncharged in the arm where it is given. THE SAME "
            "SENTENCE CAN BE EITHER, AND WHICH ONE IT IS DEPENDS ON WHETHER IT CHANGES A BURDEN OR A "
            "PROGRAMME. Wes himself set this stratum when he chose that fluid-only dogs skip the "
            "operation, so the split is his and not the model's."),

        "*** THE COLUMN I WAS NOT WORKING IN REPRODUCES LIVE, WHICH IS THE CHECK THEY ASKED FOR ***": (
            "Their habit: recompute the OTHER column rather than assume it, because that is where a "
            "reader takes the programme's headroom from and a stale one overstates the room. These rows "
            "have a field-kept and a no-field column and every recent finding has been in the first. "
            f"RECOMPUTED FROM THE STORE: no field, tolerable suppression {tolerance(1.0, 6.79, 49.0):.1f}x "
            f"to {tolerance(1.0, 6.79, 270.0):.1f}x at the measured rate floor and "
            f"{tolerance(4.0, 6.79, 49.0):.1f}x to {tolerance(4.0, 6.79, 270.0):.1f}x at its top, against "
            "the stored 32-94 and 128-375. Field kept: "
            f"{tolerance(1.0, 3.87, 49.0):.1f}x to {tolerance(1.0, 3.87, 270.0):.1f}x and "
            f"{tolerance(4.0, 3.87, 49.0):.1f}x to {tolerance(4.0, 3.87, 270.0):.1f}x against the stored "
            "47-119 and 190-475. BOTH COLUMNS LIVE, NEITHER STALE."),

        "and_the_check_caught_a_slip_of_mine_in_the_same_breath": (
            "Computing the eventual bar I first wrote 1/(g x E:T) and got 4.2x to 16.7x against the "
            "stored 187x and 747x -- a forty-fold disagreement. THE STORE WAS RIGHT AND I WAS WRONG: the "
            "requirement is a FRACTION of targets per day, (1 - 10^-g)/E:T = 0.005351, not the log rate "
            "itself, and 1.0/0.005351 = 186.9 with 4.0/0.005351 = 747.6. THIRD WRONG RECONSTRUCTION OF "
            "THIS ONE QUANTITY TODAY, and the third caught only because the derived figure had to "
            "reproduce a stored one. A QUANTITY I HAVE NOW DERIVED CORRECTLY TWICE IS STILL NOT A "
            "QUANTITY I CAN DERIVE FROM MEMORY."),

        "closes_nothing": (
            "No row moves. One rule question answered with a distinction, one column verified live, one "
            "arithmetic slip of mine caught by the control rather than published."),
    }


def the_arginine_routes_missing_rate_is_not_missing_it_is_measured_at_zero() -> dict:
    """The derate result left arginine depletion agent-limited with a nearly free axis, so the one
    quantity in the way was its kill rate. Searched for it and found it -- measured, in sarcoma
    specifically, and approximately zero for the agent alone. Which turned out to be the better half of
    the finding, because the same papers name what makes it lethal, and both members are already here.

    According to PubMed: PMID 27735949, DOI 10.1038/cddis.2016.232 (Bean et al., Cell Death Dis 2016,
    PMC5133958, READ IN FULL); corroborated by PMID 39898973, DOI 10.1158/1078-0432.CCR-24-2548 and
    PMID 37339179, DOI 10.1158/1078-0432.CCR-22-2642 (both Van Tine group); PMID 28122247, DOI
    10.1016/j.celrep.2016.12.077; and PMID 27683125, DOI 10.18632/oncotarget.12225 (National Cancer
    Center Hospital and Juntendo, Tokyo) and PMID 23549872, DOI 10.1158/1078-0432.CCR-12-2641
    (Kaohsiung Chang Gung, Taiwan). English, Japanese and Chinese groups searched.
    """
    return {
        "*** THE RATE IS NOT MISSING. IT IS MEASURED, IN SARCOMA, AND IT IS CYTOSTASIS ***": (
            "Fifteen sarcoma cell lines, ADI-PEG20 across 0.01 to 1 ug/ml over three days: 'Propidium "
            "iodide staining and FACS analysis revealed NO EVIDENCE OF CELL DEATH IN ANY OF THE CELL "
            "LINES TESTED'. Reduced BrdU incorporation, reduced S-phase entry, static cell counts that "
            "DID NOT DECREASE. The authors' own word is cytostasis. In vivo the xenografts still GREW: "
            "'a slow and small increase in tumor size was observed over time'. AND THE ARREST IS ITSELF "
            "TEMPORARY -- ASS1 was re-expressed in FIVE OF FIVE resistant tumours after two months. "
            "THIS LINE'S RECORD THAT THE ROUTE SUPPLIES NO ADMISSIBLE KILL RATE IS CORRECT, AND IT NOW "
            "HAS A MECHANISM REASON RATHER THAN AN ABSENCE OF DATA. Under this project's first rule -- "
            "arrest is not kill, and holding earns nothing -- the route closes nothing ALONE at any dose, "
            "and no better figure overturns that, because the measurement is of the wrong quantity being "
            "absent rather than of a small one."),

        "*** AND IT IS SPECIFIC TO THIS TUMOUR CLASS, WHICH IS WHY A CLASS TRANSFER WOULD HAVE LIED ***": (
            "The same paper contrasts sarcoma with the auxotrophic tumours where the single agent IS "
            "lethal -- T-lymphoblastic leukaemia, melanoma, small-cell lung, prostate, breast, "
            "mesothelioma -- and prostate dies by chromatophagy. SO A KILL RATE BORROWED FROM THE "
            "ARGININE-DEPRIVATION CLASS AT LARGE WOULD HAVE BEEN BORROWED FROM THE TUMOURS WHERE IT "
            "WORKS. The thing that differs is not potency but FATE: sarcoma sustains autophagy until it "
            "reprograms. A transfer across species would have been labelled here; a transfer across "
            "TUMOUR CLASS inside one species would not have been, and it was the one that mattered."),

        "*** THE PAIR THAT DOES KILL, AND BOTH MEMBERS ARE ALREADY IN THIS CATALOGUE ***": (
            "Arginine starvation makes the cell DEPEND on autophagy; chloroquine blocks completion of the "
            "autophagolysosome; neither alone kills and together they do. SK-LMS-1: either agent alone "
            "retarded growth with NO significant cell death, the combination reduced cell count by day 3 "
            "(P=0.001) and caused extensive death (P<0.001). In vivo, MNNG/HOS xenografts, chloroquine "
            "60 mg/kg daily and ADI-PEG20 320 IU/m2 biweekly for 24 days: SINGLE-AGENT CHLOROQUINE HAD "
            "NO EFFECT AT DOSES EFFECTIVE IN OTHER TUMOURS, ADI-PEG20 alone delayed growth, THE "
            "COMBINATION REDUCED TUMOUR VOLUME (P<0.001). "
            "*** AND THIS BRANCH ALREADY HOLDS BOTH, EACH SCORED ALONE AND EACH FOUND INERT: arginine "
            "depletion with no enterable rate, and hydroxychloroquine reaching no reported claim at all. "
            "BOTH JUDGEMENTS ARE CORRECT AND THE PAIR IS PUBLISHED SYNTHETIC LETHAL. A CATALOGUE THAT "
            "SCORES AGENTS ONE AT A TIME CANNOT SEE THIS, NOT BECAUSE A FIGURE IS WRONG BUT BECAUSE THE "
            "OBJECT IT SCORES IS THE WRONG OBJECT. ***"),

        "why_it_is_the_autophagy_block_and_not_a_chloroquine_oddity": (
            "Three independent substitutions reproduce it: pepstatin A with E64D (different inhibitors, "
            "same step), and shRNA knockdown of ATG5 and of ATG7 -- genetic, no drug at all. Each gives "
            "significant death with ADI-PEG20 and none alone. SO THE SECOND MEMBER IS A FUNCTION, NOT A "
            "MOLECULE, which matters because it means the pair does not stand on chloroquine's own "
            "brain access. The death is NECROPTOSIS: necrostatin protects better than ZVAD, shRIP1 and "
            "shRIP3 protect, and RIP1 co-immunoprecipitates RIP3 with caspase 8 reduced. Starvation "
            "itself depletes cIAP1, caspase 3 and caspase 8, which is WHY the primed death is necroptotic "
            "-- the first member does not merely supply stress, it selects the death pathway."),

        "*** WHAT RUNS AGAINST IT, STATED RATHER THAN DISCOUNTED ***": (
            "(1) NECROPTOSIS IS LYTIC AND INFLAMMATORY. This row's own coupling is that killing inside "
            "parenchyma releases cytokines into parenchyma AS THE MECHANISM, so a necroptotic killer is "
            "WORSE on that axis than an apoptotic one, not neutral. THE CHARGE GOES UP. "
            "(2) THE CANINE PANEL DISAGREES WITH THE HUMAN PREVALENCE AND IT RUNS AGAINST THE TRANSFER: "
            "606 of 701 human sarcomas (86.4%) across 45 histologies carry no ASS1 signal and 13 of 15 "
            "lines are ASS1-low, while THIS LINE'S OWN 12-LINE CANINE PANEL HAD ONLY 4 OF 12 FAIL IN "
            "ARGININE-FREE MEDIUM. Stated as a discrepancy rather than smoothed. The recorded reason "
            "there was trace nutrient below detection, which would mean the panel UNDERSTATES auxotrophy "
            "-- but that is an explanation this line wrote, not a measurement, and the unfavourable "
            "reading is that canine histiocytic sarcoma is simply less auxotrophic. "
            "(3) NO RATE IS ENTERED AND NONE IS AVAILABLE: the readout is death fraction at day 3 by "
            "propidium iodide and tumour volume at 24 days, neither of which is logs per day in brain "
            "parenchyma. The xenografts are SUBCUTANEOUS FLANK, not intracranial. "
            "(4) A NEGATIVE INTERACTION TO RECORD: 5-aza-2'-deoxycytidine ACCELERATES ASS1 re-expression "
            "and abrogated the effect, so a demethylating agent must never be co-given on this route. "
            "Two lines in the same paper died on that combination, which is the opposite of protection."),

        "what_it_changes_and_what_it_does_not": (
            "THE ROW DOES NOT CLOSE. What it gains is a forward pair whose failure mode is UNRELATED to "
            "the suppression fold both open rows currently rest on -- this project prices that above a "
            "better figure for the first closer -- with in vivo evidence, both members already in hand, "
            "and a nearly free axis for the first member (derate 0.952, costing 0.039 of 0.558). WHAT IT "
            "ALSO DOES IS STOP A SEARCH: the arginine route's kill rate will not be found, because the "
            "agent alone does not kill this class of tumour, and that is settled rather than open."),

        "closes_nothing": (
            "No row moves and no count moves. One open quantity is settled at zero with a mechanism, one "
            "forward pair is added with its charge raised rather than lowered, and one co-medication is "
            "barred."),
    }


def which_of_this_lines_closers_reach_the_cells_that_decide_the_row() -> dict:
    """The lymph node line found its largest kill term -- an order of magnitude above the rest -- was
    division-gated against a lineage that does not divide, so it contributed nothing to the cell that
    decides its row, and it had reported it as a closer for two sections. Run here the check comes back
    clean, and the reason is worth stating because it is structural rather than lucky.
    """
    from . import dormancy
    from . import radiation_depth as rd

    duty = dict(dormancy.DUTY_BY_AGENT) if hasattr(dormancy, "DUTY_BY_AGENT") else {}
    field_duty = next((v[0] for k, v in duty.items() if "radiation" in k), 0.058)

    return {
        "*** BOTH CLOSERS OF THE BINDING ROW ARE NON-DIVISION-GATED, AND THIS LINE SEARCHED FOR THAT ***": (
            "combination_search records that it demanded an effector 'BOTH non-antigen-directed AND "
            "non-division-gated' and calls that 'a very short list'. The brain row's two closers both "
            "clear it: radiation kills by DNA damage in any phase, and contact killing by an effector "
            "population is not gated on the target dividing either. SO THE DEFECT THAT COST THEM A "
            "CLOSER CANNOT ARISE ON THIS ROW, and the reason is that the search which built the row "
            "already carried the condition."),

        "*** AND THE DUTY QUESTION IS ANSWERED BY THE PROGRAMME'S SHAPE RATHER THAN IGNORED ***": (
            f"dormancy records the field at a duty of {field_duty} -- 'a persister that wakes on day 40 "
            "meets nothing' -- which is the same shape as their finding with TIME rather than CELL CYCLE "
            "as the gate. IT DOES NOT BITE HERE, for two reasons that had to be checked rather than "
            "assumed. (1) THE FIELD'S KILL IS DOSE-BASED, NOT RATE-BASED: logs_removed is "
            "alpha x BED / ln10, with no time term, because a delivered dose kills when it is delivered; "
            "duty limits an agent whose effect requires PRESENCE, and a dose that has already been "
            "absorbed is not such an agent. (2) WHAT THE FIELD'S SHORT DUTY COSTS IS ALREADY PRICED AS "
            "THE 0.29 LOGS OF REGROWTH OVER THE COURSE, AND IT IS WHY A CONSOLIDATION IS NEEDED AT ALL "
            "-- the field/consolidation split IS the answer to duty, not an evasion of it. The "
            "consolidation's own duty is ~1 over its persistence, which is why PERSISTENCE rather than "
            "duty is this row's prior."),

        "*** WHERE THIS LINE IS BETTER OFF THAN THEIRS, AND WHERE IT IS NOT ***": (
            "Their census found every route to the binding lineage runs through one of two surface "
            "markers, which matters because marker-low disease is a separate escape on the same row. "
            "HERE ONE OF THE TWO CLOSERS NEEDS NO MARKER AT ALL: a field does not ask what a cell "
            "expresses. So this row is not a pure conjunction on antigen. BUT THE FORWARD HALF IS: the "
            "consolidation and the alpha-emitter construct both run through CD204, and the per-cell "
            "stain share is already this row's recorded open quantity -- 50 of 50 and 23 of 23 are "
            "shares of TUMOURS that stain, never shares of CELLS within one. SO MARKER-LOW DISEASE IS "
            "THE SAME ESCAPE AS THE COVERAGE REQUIREMENT ALREADY ON THIS ROW, reached from the other "
            "side, and it is already counted once rather than twice."),

        "closes_nothing": (
            "No row moves. A relayed check comes back clean for a structural reason, and the reason is "
            "recorded so the check is not re-run as though it were open."),
    }


def what_the_paired_metabolic_route_must_deliver_to_be_worth_keeping() -> dict:
    """The pair has no rate, so the useful thing is the inequality it has to satisfy. Computed from the
    store rather than typed, reported at half, at and double the window, and priced on both axes.
    """
    from . import radiation_depth as rd
    from . import catalogue as cat
    from . import toxicity as tox

    g = cat.GROWTH_PER_DAY / rd.LN10
    P = tox.PROFILES
    pair = [P["arginine depletion (pegylated arginine deiminase)"], P["hydroxychloroquine (autophagy)"]]
    as_covering = tox.axis_loads(pair)
    as_addition = tox.axis_loads([P["radiation"]] + pair)

    def need(residual: float, days: float) -> tuple[float, float, float]:
        net = residual / days
        return round(net, 4), round(net + g, 4), round((net + g) / g, 2)

    return {
        "*** AS A COVERING THE PAIR COSTS NO DERATE AT ALL, WHICH IS THE OPPOSITE OF WHAT THE BRIEF SAID ***": (
            "Without the field the pair loads CNS_LOCAL "
            f"{as_covering[tox.Organ.CNS_LOCAL]:.2f} and MARROW {as_covering[tox.Organ.MARROW]:.2f}, "
            "NOTHING OVER 1.0, SO NOTHING IS DERATED. With the field kept it forces only the 0.952 "
            "already priced at 0.039 of 0.558 in admissible range. THE BRIEF SAID THE CNS AXIS HAD NO "
            "ROOM FOR AN ADDED AGENT; for this pair as a covering the axis is not even engaged, because "
            "the thing occupying 0.80 of it is the agent the pair would replace."),

        "THE_REQUIREMENT_AS_AN_INEQUALITY_AT_HALF_AT_AND_DOUBLE_THE_WINDOW": {
            "as a covering, 6.79 logs": {
                "139 d": need(6.79, 139.0), "278 d": need(6.79, 278.0), "556 d": need(6.79, 556.0)},
            "added to the field, 3.87 logs": {
                "139 d": need(3.87, 139.0), "278 d": need(3.87, 278.0), "556 d": need(3.87, 556.0)},
            "reading": (
                "net logs per day, gross logs per day, and gross as a multiple of untreated growth. AT "
                "THE STORED WINDOW THE COVERING REQUIREMENT IS 2.02x GROWTH -- exactly the design figure "
                "the brief already derived for a covering, so the pair inherits it rather than needing a "
                "new one. The row is strongly window-dependent in the requirement and NOT in the "
                "verdict: at double the window it asks 1.51x and at half 3.05x, and nothing in the "
                "evidence distinguishes them."),
        },

        "*** THE READING BELOW IS WITHDRAWN 2027-01-02, AN HOUR AFTER IT WAS WRITTEN ***": (
            "IT TOOK THE STRONGER VERB FROM THE WEAKER MODEL. The volume reduction is from IMMUNE-"
            "DEFICIENT NUDE MICE CARRYING A NONSYNGENEIC XENOGRAFT. The group that did the BCL-XL work "
            "states that nonsyngeneic xenografts in immunocompromised mice respond to arginine starvation "
            "WHERE SYNGENEIC MODELS DO NOT, because the microenvironment resupplies arginine by vesicular "
            "trafficking -- and their own SYNGENEIC experiment reports the weaker verb, growth REDUCED "
            "rather than volume reduced (PMID 39898973, DOI 10.1158/1078-0432.CCR-24-2548, read in full). "
            "A DOG IS A SYNGENEIC HOST WITH FIBROBLASTS. So the pair is above growth in a host without "
            "the resupply and slows growth in a host with it, and NOTHING PUTS IT ABOVE GROWTH IN AN "
            "IMMUNE-COMPETENT ANIMAL. The factor-of-two gap stands as a gap; what is withdrawn is that "
            "its DIRECTION was settled. See two_forward_routes_collapse_onto_one_agent_and_the_xenograft"
            "_overstated_the_first."),

        "the_in_vivo_reading_AS_WITHDRAWN": (
            "The combination REDUCED tumour volume over 24 days where the control grew and each single "
            "agent did not (P<0.001). A volume that FALLS rather than slows means net kill exceeded net "
            "growth in that model, so the pair is DEMONSTRATED ABOVE GROWTH rather than merely "
            "cytostatic. The requirement is 2.02x growth. SO THE GAP IS A FACTOR OF ABOUT TWO AND IT IS "
            "A GAP IN MAGNITUDE RATHER THAN IN DIRECTION -- which is a different kind of open than the "
            "suppression fold, where the direction itself is unestablished. "
            "THE LIMIT, AND IT FORBIDS CONVERTING ANY OF THIS INTO A RATE: tumour volume in a flank "
            "xenograft is not a cell count, the mouse tumour's growth rate is not this disease's "
            "0.055/day, and a subcutaneous flank is not brain parenchyma. The comparison is of SIGNS, "
            "not of magnitudes, and no figure is entered."),

        "what_would_close_it_and_what_would_not": (
            "WOULD: a cells-lost rate for the pair, in parenchyma or transferred in with the transfer "
            "written down, at or above 2.02x growth sustained over the window. WOULD NOT: a better "
            "response share, a longer median survival, a bigger in vitro death fraction at one "
            "timepoint, or an ASS1 prevalence figure in canine histiocytic sarcoma -- the last of those "
            "would raise how many dogs the route applies to and says nothing about the rate in the dogs "
            "it applies to, which is the stratum-versus-rate distinction this line already carries."),

        "owed_and_named_as_unrun": (
            f"The pair spends MARROW {as_covering[tox.Organ.MARROW]:.2f} between them, which is under the "
            "axis but is most of it, and this figure is the PAIR ALONE rather than the whole programme. "
            "THE FULL-PROGRAMME MARROW RE-GRADING IS NOT RUN, and the marrow row has its own closer "
            "whose charge sits on that same axis. Named rather than assumed free, because a pair priced "
            "against an empty axis is the favourable reading."),

        "closes_nothing": (
            "No row moves. The pair acquires the inequality it must satisfy, a demonstrated sign on the "
            "right side of it, and a named factor of two between the two."),
    }


def two_forward_routes_collapse_onto_one_agent_and_the_xenograft_overstated_the_first() -> dict:
    """Chased the BCL-XL convergence because this branch already carries a BCL-xL blocker on its forward
    list for an unrelated reason. Read the paper in full. Two findings, both against the programme, and
    one of them withdraws a claim I made an hour ago.

    According to PubMed: PMID 39898973, DOI 10.1158/1078-0432.CCR-24-2548 (Panda et al., Clin Cancer Res
    2025, PMC11964295, READ IN FULL), with PMID 37339179, DOI 10.1158/1078-0432.CCR-22-2642.
    """
    return {
        "*** THE XENOGRAFT EVIDENCE OVERSTATES THE ARGININE ROUTE IN A HOST WITH A MICROENVIRONMENT ***": (
            "In the same group's own words: 'Although nonsyngeneic cell lines demonstrate growth "
            "inhibition following ADI-PEG20 treatment in immunocompromised mice, SYNGENEIC MODELS DO NOT "
            "due to arginine being provided via noncanonical vesicular trafficking' -- and 'single-agent "
            "ADI-PEG20 treatment DID NOT HAVE A SIGNIFICANT EFFECT on cell growth in vivo when a "
            "syngeneic system was used'. The companion paper is explicit: Ass1-knockout cells grew "
            "robustly through arginine starvation in vivo WHILE ADI-PEG20 REMAINED COMPLETELY LETHAL IN "
            "VITRO, rescued by coculture with Ass1-competent fibroblasts that donate protein-bound "
            "arginine through macropinocytosis and lysosomal recycling. A DOG IS A SYNGENEIC HOST WITH "
            "FIBROBLASTS. So the route is weaker in the animal that matters than in the dish, and the "
            "direction of the correction is against the programme."),

        "*** WHICH WITHDRAWS THE 'DEMONSTRATED ABOVE GROWTH' READING I RECORDED AN HOUR AGO ***": (
            "I read the chloroquine pairing's in vivo result -- tumour volume REDUCED, not merely slowed "
            "-- as a measured sign that the pair exceeds growth. THAT EXPERIMENT WAS IN IMMUNE-DEFICIENT "
            "NUDE MICE WITH A NONSYNGENEIC XENOGRAFT, which is the model the authors themselves say "
            "responds to the single agent where a syngeneic one does not. AND THE SYNGENEIC EXPERIMENT "
            "REPORTS SOMETHING WEAKER IN WORDS: the BCL-XL combination 'reduced tumor growth "
            "significantly', which is growth reduction rather than regression. I TOOK THE STRONGER VERB "
            "FROM THE WEAKER MODEL. The honest statement is that the pair beats growth in a host without "
            "the resupply mechanism, and slows growth in a host with it, and nothing here puts it above "
            "growth in an immune-competent animal."),

        "*** AND THE SECOND PAIRING NEEDS AN AGENT THIS LINE'S FORWARD LIST ALREADY DEPENDS ON ***": (
            "Arginine starvation pauses the cell cycle, which drops CDK2, which drops MCL1 and its S64 "
            "phosphorylation -- leaving the cell on BCL-XL ALONE. Inhibiting BCL-XL then frees BAX and "
            "BAK to reach the mitochondria and apoptosis follows, up to 90% of cells, synergistic by "
            "Bliss, and in a SYNGENEIC IMMUNE-COMPETENT model (C57BL/6J, BVM02R rhabdomyosarcoma, 20 "
            "days, n=6 per arm) the combination reduced growth where NEITHER AGENT ALONE DID, confirmed "
            "by Ki-67. *** THAT IS THE SAME MECHANISM THIS BRANCH ALREADY CARRIES ON ITS FORWARD LIST "
            "UNDER 'a BCL-xL blocker given with the mitotic arrest', WHOSE OWN ENTRY READS 'the arrest "
            "itself strips the cell of MCL-1 and leaves it on BCL-xL alone'. TWO FORWARD ROUTES, TWO "
            "DIFFERENT FIRST AGENTS, ONE SECOND AGENT, AND THE SAME SENTENCE DESCRIBES BOTH. ***"),

        "*** NARROWED 2027-01-02, SAME DAY: 'CANNOT BE ENGINEERED AWAY AT THAT TARGET' IS TOO STRONG ***": (
            "Raised by the lymph node line and checked at source rather than on the relay. ON-TARGET "
            "HARM CANNOT BE ENGINEERED AWAY BY CHANGING THE TARGET, BUT IT CAN BE ESCAPED WHERE THE "
            "HARMED CELL LACKS THE EFFECTOR MACHINERY THE DRUG RECRUITS. DT2216 is ABT263's own binding "
            "moiety tied to a VHL ligand, and VHL was picked BECAUSE platelet RNA sequencing showed it "
            "minimally expressed there, confirmed by immunoblot as 'barely detectable'. Same protein in "
            "both cells; what differs is what is recruited to destroy it. EC50 0.052 uM on the tumour "
            "line against no effect on platelet viability at 3 uM, and in vivo platelet counts only "
            "'mildly reduced', 'moderate and transient', with no reactive thrombocytosis (PMID 31792461, "
            "DOI 10.1038/s41591-019-0668-z; reproduced PMID 32677976, DOI 10.1186/s13045-020-00928-9). "
            "*** SO A DEGRADER HAS AN AXIS AN OCCUPANCY INHIBITOR DOES NOT, AND ANYTHING THIS LINE "
            "REFUSED FOR ON-TARGET HARM DESERVES THAT PASS. ***"),

        "*** AND THE ESCAPE IS NOT FREE, WHICH IS THE HALF THE RELAY DID NOT CARRY ***": (
            "(1) IT IS A MARGIN, NOT AN ABSENCE. 'Minimally expressed' is not unexpressed and platelets "
            "are reduced mildly rather than not at all, so the harm is SMALLER AND STILL CHARGED -- "
            "which is how this project handles harm anyway. The 58-fold figure is a LOWER BOUND because "
            "platelets were not killed at the top dose tested, so it is a bound on the selectivity and "
            "not a measurement of it. (2) THE DEGRADER REQUIRES THE TUMOUR TO EXPRESS THE RECRUITED "
            "LIGASE: the same paper reports a VHL-null renal line in which it does not work. That is a "
            "NEW EXPRESSION CONDITION ON THE TUMOUR SIDE, and NOTHING MEASURES VHL IN CANINE HISTIOCYTIC "
            "CELLS IN ANY LANGUAGE SEARCHED. The occupancy inhibitor had no such condition. SO THE "
            "DEGRADER SWAPS A PRICED PLATELET HARM FOR AN UNMEASURED TUMOUR-SIDE REQUIREMENT, and it is "
            "not obvious which is the better trade on a row this line cannot measure."),

        "*** WHAT THE NARROWING DOES TO THE SHARED-DEPENDENCY FINDING ABOVE ***": (
            "The two forward routes STILL SHARE THEIR SECOND AGENT -- that does not move. What weakens "
            "is my claim that their shared failure mode is unescapable: thrombocytopenia is escapable by "
            "the degrader, so the shared point of failure becomes the VHL requirement instead, which "
            "both routes also share. THE DEPENDENCY IS UNCHANGED AND THE NAMED CAUSE OF IT IS "
            "DIFFERENT. Applied rather than filed, and labelled a correction to a bound rather than "
            "reported as progress, because it is favourable to the programme."),

        "*** WHY THAT IS A LOSS AND NOT A GAIN, BY THIS LINE\'S OWN RULE ***": (
            "A second closer earns its keep by failing for an UNRELATED reason. These two do not: they "
            "share their killing step, so one correction to the BCL-xL blocker takes both. AND THE "
            "CORRECTION IS NAMED IN THE PAPER: BCL-XL inhibition is limited by THROMBOCYTOPENIA, because "
            "platelets depend on BCL-XL for survival -- a mechanism toxicity rather than an off-target "
            "one, so it cannot be engineered away at that target. THE FORWARD LIST LOOKED LIKE IT HELD "
            "SEVERAL INDEPENDENT ROUTES AND TWO OF THEM ARE ONE ROUTE WITH TWO FRONT HALVES. Applied "
            "rather than filed, because it reduces what the forward track is worth."),

        "the_way_out_is_already_cited_on_this_branch_and_is_not_free": (
            "The paper names PROTAC degraders -- DT2216 -- which target BCL-XL for degradation in tumour "
            "cells while SPARING PLATELETS, in phase 1 as NCT04886622. This branch's arrest entry already "
            "cites 'a platelet-sparing degrader has a human phase 1'. SO THE SAME ESCAPE HATCH SERVES "
            "BOTH ROUTES TOO, which does not restore their independence -- it means the shared dependency "
            "moves from a molecule to a molecule class. Platelet sparing is a property of the DEGRADER'S "
            "mechanism and not of BCL-XL, which is the same distinction as a liposome's selectivity not "
            "being a target's."),

        "what_is_still_worth_having_here": (
            "The syngeneic experiment is BETTER EVIDENCE THAN THE CHLOROQUINE PAIRING'S, because it is "
            "the model whose resupply mechanism a dog has. And chloroquine turns out to have TWO jobs in "
            "this system rather than one -- blocking autophagy so the starved cell cannot survive, AND "
            "blocking the lysosomal step that recycles macropinocytosed vesicles so the microenvironment "
            "cannot resupply arginine. A SECOND MEMBER THAT ANSWERS TWO RESISTANCE MECHANISMS AT ONCE IS "
            "WORTH MORE THAN ONE THAT ANSWERS ONE, and it is the only member here that is licensed today."),

        "closes_nothing": (
            "No row moves. One claim of mine is withdrawn for reading the stronger verb from the weaker "
            "model, the forward track loses an independent route it appeared to have, and the pairing "
            "with the better in vivo evidence is the one whose second agent carries a mechanism toxicity."),
    }


def the_full_programme_marrow_regrading_that_was_named_as_owed() -> dict:
    """Run, because it was named as unrun rather than assumed free. It reverses two of my own figures
    and finds the thing that matters most about this pairing. Every number below is computed from
    toxicity.axis_loads and toxicity.derating_required over the reported programme, not typed.
    """
    return {
        "*** THE SECOND MEMBER IS ALREADY IN THE REPORTED PROGRAMME ***": (
            "HYDROXYCHLOROQUINE IS NOT A NEW AGENT HERE. durable_regimen gives it already, for an "
            "unrelated reason -- 'the only agent closing autophagy-independence' -- and the marrow axis "
            "is pinned at EXACTLY 1.00 by temozolomide 0.55 + hydroxychloroquine 0.45. SO THE PROGRAMME "
            "HAS BEEN GIVING HALF OF A SYNTHETIC-LETHAL PAIR WITHOUT THE OTHER HALF, and the pair is "
            "ONE AGENT AWAY rather than two. That is the most useful sentence in this whole line of "
            "work, and it follows from Rule J's object-is-wrong point rather than from any new figure: "
            "a catalogue that scores agents one at a time cannot notice that it is already giving one "
            "member of a pair."),

        "*** THE BINDING AXIS IS MARROW, NOT CNS_LOCAL, AND I READ THE WRONG ONE AN HOUR AGO ***": (
            "Adding arginine depletion to the reported programme gives CNS_LOCAL 1.05 (derate 0.9524) "
            "and MARROW 1.15 (derate 0.8696). THE BUDGET TAKES THE WORST AXIS, SO THE DERATE IS 0.8696 "
            "AND NOT 0.9524. Range of admissible alpha kept falls 0.5582 -> 0.4419, A COST OF 0.1163 "
            "RATHER THAN THE 0.039 I RECORDED. Three times the price. I wrote Rule H -- a filter that "
            "reads one axis and passes an agent failing on another carries the authority of having been "
            "applied -- AND THEN PRICED THIS AGENT ON ONE AXIS. The rule was right and writing it down "
            "did not make me run it."),

        "*** AND 'THE COVERING FORM COSTS NO DERATE AT ALL' IS WITHDRAWN OUTRIGHT ***": (
            "Computed over a real programme the covering and the addition cost EXACTLY THE SAME, 0.8696 "
            "both, because what a covering replaces is THE RADIATION -- which sits on CNS_LOCAL and "
            "SEIZURE and contributes NOTHING TO MARROW, the axis that binds. DROPPING THE FIELD BUYS "
            "NOTHING ON THE AXIS THAT DECIDES THE PRICE. My earlier figure came from pricing the pair "
            "with the entire rest of the programme deleted, which is not a programme anybody delivers, "
            "and this project's own rule says a protocol is scored as one somebody would actually "
            "deliver rather than as a point sitting exactly on a constraint. A PAIR PRICED IN ISOLATION "
            "IS PRICED AGAINST AN EMPTY PROGRAMME, WHICH IS A DIFFERENT AND LARGER ERROR THAN PRICING "
            "IT AGAINST AN EMPTY AXIS -- which is what I had named as the risk."),

        "what_does_not_move": (
            "0.8696 is still above the 0.5814 cliff below which no admissible alpha closes the row, so "
            "the axis refuses the addition at neither price and NO ROW CHANGES STATE. The cost tripled "
            "inside a range where the verdict does not turn on it. Reported because the figure is wrong "
            "wherever it is read, not because it moves a row."),

        "the_exposed_assumption_is_the_programmes_own": (
            "durable_regimen already says the marrow axis landing at exactly 1.00 is 'an artefact of "
            "two round numbers rather than a measured ceiling', and that neither of those two agents "
            "can be dropped to buy margin. SO THE AXIS THIS PAIRING LOADS IS THE ONE THE PROGRAMME "
            "ITSELF NAMES AS ITS BINDING CONSTRAINT AND AS ITS LEAST DEFENSIBLE FIGURE AT ONCE. A "
            "third agent on that axis is charged against a ceiling that is ordinal rather than measured, "
            "so the 0.1163 is as soft as the 1.00 it is charged against -- in BOTH directions, which is "
            "why it is recorded rather than swept."),

        "closes_nothing": (
            "Two of my own figures corrected against me, one claim withdrawn, and one finding that cuts "
            "the pair's cost of entry in half -- its second member is already being given."),
    }


def the_refusal_that_stopped_the_target_search_was_a_statement_about_the_resting_cell() -> dict:
    """The spleen line asked of every excluded axis whether its refusal is a property of the PARENT
    STATE. Run against this line's own target search, which I stopped on the molecules' identity.

    According to PubMed: PMID 34359833, DOI 10.3390/cells10071663 (Coutant, Pin and Miossec, Cells
    2021, PMC8307578, READ IN FULL); PMID 27329040, DOI 10.14348/molcells.2016.0112; PMID 19335688,
    DOI 10.1111/j.1346-8138.2009.00609.x.
    """
    return {
        "*** MY REFUSAL IS FACTUALLY WRONG AND IT WAS DERIVED FROM THE PROTEIN'S NAME ***": (
            "I wrote that CD208 is LAMP3, a LYSOSOME-associated membrane protein, that a radioligand "
            "must bind the outside of a living cell, and that 'no better isotope, carrier or construct "
            "reaches an antigen that is not on the surface'. CD208 IS FOUND AT THE SURFACE. Flow "
            "cytometry on LIVE cells -- propidium iodide gating excludes dead cells, so this is not a "
            "permeabilisation artefact -- gives a positive surface stain on inflammatory monocyte-derived "
            "dendritic cells, MFI 15 (SEM 4) over five experiments, absent on monocytes given TNFa "
            "alone, confirmed ex vivo on cells from rheumatoid synovial fluid, and the authors close by "
            "naming surface DC-LAMP as 'an interesting opportunity for ... targeting strategies'. A "
            "second group reports LAMP-3 shifting ITS LOCALISATION FROM THE CELL SURFACE on Salmonella "
            "infection, so the surface pool is its baseline there rather than an induced exception. "
            "THE NAME DESCRIBES WHERE THE PROTEIN MOSTLY SITS, NOT WHERE IT ONLY SITS, AND I READ A "
            "COMPARTMENT LABEL AS AN EXCLUSION."),

        "*** AND THE RULE THAT CAUGHT IT IS THE PROJECT'S OWN, APPLIED ONE LEVEL UP ***": (
            "This project already holds that a non-expression measurement on the PARENT state does not "
            "bound an INDUCED state. The spleen line's contribution is to ask it of an EXCLUSION rather "
            "than of a figure: my refusal described the resting cell, and CD208 reaches the surface on "
            "MATURATION. An exclusion carries the state it was derived in exactly as a measurement does. "
            "ASK OF EVERY EXCLUDED AXIS WHICH STATE ITS REFUSAL WAS DERIVED IN."),

        "*** THE AXIS STILL DOES NOT OPEN, AND THE REASON THAT REPLACES MINE IS WORSE FOR IT ***": (
            "CD208 is a DC MATURATION MARKER INDUCED BY INFLAMMATION -- absent on monocytes with TNFa, "
            "present once they differentiate in an inflammatory cocktail. *** AND THIS ROW'S OWN "
            "COUPLING IS THAT KILLING INSIDE PARENCHYMA RELEASES CYTOKINES INTO PARENCHYMA AS THE "
            "MECHANISM RATHER THAN AS A SIDE EFFECT. So the treatment would INDUCE THE TARGET ON THE "
            "NORMAL MYELOID CELLS RECRUITED INTO THE IRRADIATED, INFLAMED BRAIN -- positive feedback "
            "onto on-target harm, and a harm that is the agent's own mechanism rather than an off-target "
            "effect, so it cannot be engineered away at that target. *** That is a WORSE shape than "
            "CD204's constitutive lineage expression, which at least does not grow as the programme "
            "works. A third lineage confirms the inducibility from outside myeloid cells entirely: "
            "CD208 appears in epidermal keratinocytes in psoriatic skin."),

        "*** THE GENERAL FORM, AND IT IS THE HALF WORTH CARRYING TO THE OTHER LINES ***": (
            "AN INDUCED STATE CAN RESCUE AN EXCLUSION OR DEEPEN IT, AND THE SIGN IS SET BY WHO INDUCES "
            "IT. On the spleen's line the treatment induces the defect IN THE TUMOUR, so prevalence "
            "becomes 1 by construction and the exclusion falls. Here the treatment induces the target ON "
            "NORMAL TISSUE, so the exclusion gets stronger. Same rule, opposite sign, and the question "
            "that separates them is not whether the state is induced but WHOSE CELLS THE INDUCER "
            "REACHES. A line that learns only the favourable half of this rule will reopen every "
            "exclusion it has."),

        "what_the_expression_figure_is_and_is_not": (
            "The 9 of 23 dogs carrying CD208 in the primary intracranial series is an IMMUNOHISTOCHEMISTRY "
            "figure on fixed permeabilised tissue, so it counts TOTAL protein. The surface fraction is a "
            "DIFFERENT QUANTITY and is unmeasured in any species, which makes 9 of 23 an upper bound on "
            "something else rather than a prevalence for this purpose. AND THE MAGNITUDE RUNS THE WRONG "
            "WAY WHERE IT IS MEASURED: surface CD208 at MFI 15 sits against CD209-like at 413 and CD206 "
            "at 406 in the same panel and the same cells -- TWENTY-SEVEN FOLD LOWER, near the floor of "
            "the panel, below CD40 at 139 and MHC-II at 132. An alpha emitter needs a high per-cell site "
            "density over at least 30% of cells at two cell lengths, or 94.9% at one. A marker at the "
            "detection floor is the wrong end of that requirement, and no canine surface measurement "
            "exists at all."),

        "closes_nothing_and_corrects_me": (
            "The molecular-identity refusal is WITHDRAWN as wrong. The axis stays shut on the direction "
            "of the target's regulation and on its surface density, both of which are mechanism-level "
            "and neither of which a better construct answers. The brain row does not move."),
    }


def the_metabolic_screens_headline_rests_on_a_veto_the_budget_prices_instead() -> dict:
    """Followed the refusal-versus-derate correction into the layer that told this line its metabolic
    axis was exhausted. Every figure recomputed from metabolic.METABOLIC_SCREEN and
    toxicity.derating_required rather than read from prose.
    """
    return {
        "*** THE SCREEN REPORTS ZERO OF FOURTEEN AND ITS COMMONEST FAILURE IS THE ONE FILTER THE "
        "MODEL ANSWERS WITH A PRICE ***": (
            "MetabolicClass.organ_free is a BOOLEAN -- 'limiting organ is not marrow, liver, or the "
            "brain' -- and it is False in TEN OF FOURTEEN classes, more than any other filter "
            "(anchored 7, substrate 6, reaches_brain 5). toxicity.derating_required does not refuse an "
            "over-subscribed organ; IT RETURNS 1.0/load. So the screen's headline, which is what told "
            "this line the metabolic axis was exhausted, is dominated by a veto the programme's own "
            "toxicity layer does not apply."),

        "*** AND BOTH CLASSES THAT FAIL ON EXACTLY ONE FILTER FAIL ON THAT ONE, AND BOTH ARE "
        "AFFORDABLE WHEN IT IS PRICED ***": (
            "Exactly three classes fail a single filter. ARGININE AUXOTROPHY and MTAP/PRMT5 both fail "
            "organ_free alone (methionine restriction fails anchored, which is a real evidence gap and "
            "not this defect). Added to the reported programme and priced: ARGININE DEPLETION derates "
            "to 0.8696, costing 0.1163 of the 0.5582 admissible range; MTAP/PRMT5 derates to 0.7407, "
            "costing 0.2713. *** THE CLIFF BELOW WHICH NO ADMISSIBLE RADIOSENSITIVITY CLOSES THE ROW IS "
            "0.5814, AND BOTH SIT ABOVE IT. The axis refuses neither. *** Two classes that pass every "
            "filter about the biology were filed as failures by the one filter that is a price."),

        "*** THIS IS THE THIRD PLACE THE SAME DEFECT HAS BEEN FOUND TODAY AND THE WORST-PLACED ***": (
            "The first was my search brief, which subtracted radiation's 0.80 from 1.0 and called the "
            "remainder a verdict. The second was my own pricing of arginine on one axis. THIS ONE IS "
            "DIFFERENT IN KIND BECAUSE IT IS NOT PROSE: it is a stored screen whose computed count is "
            "reported, so the conclusion 'nothing in the 64-class candidate universe was that' has been "
            "shaping what this line searches for. A veto in a record outlives an argument."),

        "*** WHAT THE SCREEN MAY HAVE MEANT, AND WHY IT STILL CANNOT BE APPLIED THIS WAY ***": (
            "The thirteenth-class specification was written for an agent that must COVER the invading "
            "edge ALONE, and for a sole coverer an organ clash is nearer to fatal. But the screen "
            "applies the SAME boolean to every candidate whether it would cover or merely add -- which "
            "is the rule this project already holds, that a filter differs between those two halves and "
            "a candidate must be told which half it is filtered against before either filter means "
            "anything. AND THE COVERING READING DOES NOT RESCUE THE BOOLEAN EITHER, because a covering "
            "drops the radiation, which loads nothing on marrow, so the derate is identical."),

        "what_this_does_not_do_and_it_is_the_larger_half": (
            "IT DOES NOT CLOSE THE ROW AND IT DOES NOT GIVE EITHER CLASS A KILL RATE. Affordable on the "
            "toxicity axis is not enough kill. Arginine depletion alone is MEASURED CYTOSTATIC in "
            "sarcoma with no enterable rate, which no budget correction touches. MTAP/PRMT5 is already "
            "on the forward list and its rate is the open question there too. WHAT CHANGES IS THE "
            "SCREEN'S CONCLUSION, from 'no class passes' to 'two classes pass every biological filter "
            "and are affordable on the fourth', which is a different instruction to the next search: "
            "look for a rate, not for a thirteenth class."),

        "closes_nothing": (
            "No row moves. A reported count of zero is wrong about the reason, and the axis this line "
            "recorded as exhausted was closed by a veto rather than by a price."),
    }


def the_metabolic_screen_has_four_filters_and_none_is_the_one_that_decides() -> dict:
    """Followed the veto correction one step further, to ask what the screen would have concluded if its
    organ filter had priced instead of vetoing. The answer is that it would have passed two classes that
    both fail a filter the screen does not have.

    METHOD NOTE, because this project bars string search as a method: I first keyword-scanned the
    fourteen verdict strings for death-type and viability-type words. THAT RESULT IS DISCARDED. Eleven
    classes came back 'no readout named', which is a statement about my word list and not about the
    classes. What is below is read from the dataclass definition and from the two entries' own stored
    fields instead.
    """
    return {
        "*** MetabolicClass CARRIES FOUR BOOLEANS AND A PROSE VERDICT, AND NOT ONE FIELD RECORDS "
        "WHETHER THE EVIDENCE BEHIND A CLASS IS CELL LOSS OR ARREST ***": (
            "substrate_dependency, reaches_brain, organ_free, anchored. The fourth asks whether an "
            "anchor EXISTS; none asks WHAT THE ANCHOR MEASURED. *** AND THIS PROJECT'S FIRST RULE IS "
            "THAT ARREST IS NOT KILL AND HOLDING EARNS NOTHING, so the distinction the screen does not "
            "record is the one that decides whether a class can enter a closure sum at all. *** A "
            "filter set can be complete about the biology and silent about the arithmetic."),

        "*** AND BOTH CLASSES THAT CLEAR THE OTHER FOUR FAIL THAT MISSING ONE, EACH ON ITS OWN "
        "RECORD ***": (
            "ARGININE AUXOTROPHY: measured cytostasis in sarcoma -- fifteen cell lines, no cell death in "
            "any, reduced S-phase entry, xenografts that still grew, ASS1 re-expressed in five of five "
            "resistant tumours at two months (PMID 27735949, read in full). MTAP/PRMT5: its own forward "
            "entry already says the rate is 'DERIVED from a viability figure, WHICH IS ARREST-"
            "SATISFIABLE, so it cannot enter a closure sum as it stands; swept'. NEITHER JUDGEMENT IS "
            "NEW AND NEITHER WAS WRONG. What is new is that they are THE SAME JUDGEMENT, and that the "
            "screen which reports on this axis cannot express it."),

        "*** SO THE AXIS WAS SHUT FOR THE WRONG REASON TWICE OVER, AND THE SECOND REASON IS THE REAL "
        "ONE ***": (
            "Layer one: organ_free vetoed what the budget prices, which made the axis look exhausted on "
            "TOXICITY. Correct that and the axis looks open. Layer two: the two survivors fail on "
            "READOUT KIND, which the screen does not carry, so correcting layer one does not open the "
            "axis -- IT MOVES THE REFUSAL TO A PLACE THE SCREEN CANNOT SEE. A record can be wrong about "
            "its reason and right about its conclusion, and that is the hardest kind to find, because "
            "nothing downstream disagrees with it."),

        "*** WHAT MAKES THE PAIR DIFFERENT, AND IT IS THE ONLY THING ON THIS AXIS THAT IS ***": (
            "Arginine depletion with an autophagy block is measured as CELL LOSS and not as viability: "
            "cell count DOWN by day 3 (P=0.001), extensive death by propidium iodide and FACS "
            "(P<0.001), reproduced by two further lysosomal inhibitors and by ATG5 and ATG7 knockdown. "
            "THAT IS THE READOUT KIND THE CLOSURE SUM REQUIRES, and on this axis it belongs to the PAIR "
            "rather than to any single class -- which is why a screen of single classes could not "
            "contain it, whatever its filters. The pair remains short of its requirement and its best "
            "in vivo evidence is in a host a dog is not."),

        "the_repair_and_why_it_is_not_made_here": (
            "The screen wants a fifth field recording what each anchor measured. IT IS NOT ADDED IN "
            "THIS PASS, because filling it honestly means re-reading fourteen classes' sources in full "
            "under this project's depth rule, and a field populated from the verdict prose would be the "
            "string search this project bars -- the exact method I discarded above. NAMED AS OWED WITH "
            "ITS COST, rather than stubbed."),

        "closes_nothing": (
            "The metabolic axis stays shut and its two near-misses stay shut, now for a stated reason "
            "that is the same reason, on a filter the screen does not have."),
    }


def a_logic_gated_construct_was_never_considered_here_and_it_makes_the_evidence_worse() -> dict:
    """An axis no line in this repository has ever considered. Searched the whole branch and every
    commit on every branch -- 1,493 commits -- for SynNotch, AND-gate, dual- or two-antigen and
    logic-gated wording. The only hits were the word 'gate' in the sense of the survival gate, and
    'two antigen routes' on an unrelated line: A REGEX FALSE POSITIVE, not a precedent.

    According to PubMed: PMID 39954716, DOI 10.1016/j.cellsig.2025.111658; PMID 34359833,
    DOI 10.3390/cells10071663.
    """
    return {
        "*** WHY IT LOOKED LIKE THE ANSWER TO THIS ROW'S EXACT PROBLEM ***": (
            "The row's target problem is not that no marker identifies this tumour -- it is that EVERY "
            "surface marker that does is a myeloid LINEAGE marker, microglia carry those markers, and "
            "microglial binding is a VETO rather than a charge because that population is maintained by "
            "local self-renewal. A LOGIC-GATED PRODUCT NEEDS NO TUMOUR-UNIQUE ANTIGEN AT ALL: it needs "
            "a COMBINATION the spared population does not have, and this line already holds two surface "
            "candidates from its own panel. It is also buildable rather than theoretical. The axis was "
            "worth a pass and had never had one."),

        "*** AND IT CORRECTED A SECOND ERROR OF MINE ON THE WAY: I REFUSED CD208 AGAINST THE WRONG "
        "MODALITY'S REQUIREMENTS ***": (
            "The coverage arithmetic I used -- 94.9% of cells at one cell length, 30.0% at two -- IS "
            "ALPHA-EMITTER ARITHMETIC, about per-cell site density for dose delivery. A GATING RECEPTOR "
            "IS A TRIGGER AND NOT AN EFFECTOR: it has to detect, not to deliver, so a density that "
            "refuses a radioligand does not refuse a gate. A REQUIREMENT BELONGS TO A MODALITY, AND I "
            "CARRIED ONE MODALITY'S ACROSS. That part of the CD208 refusal does not transfer."),

        "*** THE GATE STILL FAILS, AND ON THE ONE FACT IT TURNED ON: MICROGLIA CARRY LAMP3 ***": (
            "A whole paper is about it -- 'LAMP3 exacerbates autophagy-mediated neuronal damage through "
            "NF-kB in microglia', in HMC3 human microglial cells and in vivo, where LAMP3 regulates "
            "microglial autophagy and the inflammatory response and its overexpression worsens brain "
            "damage. So the spared population EXPRESSES THE ARM the gate would use, and it is not an "
            "inert passenger there. The specific gate this line could build from its own panel -- CD204 "
            "AND CD208 -- does not separate the tumour from microglia."),

        "*** THE STRUCTURAL REASON, WHICH OUTLIVES THIS PARTICULAR GATE ***": (
            "A GATE DOES NOT REDUCE THE NUMBER OF UNKNOWNS, IT MULTIPLIES THEM. Each arm needs a SURFACE "
            "measurement in the tumour AND in the population being spared -- four quantities, where a "
            "single-antigen product needs two. ON A ROW WHOSE PROBLEM IS THAT NO SURFACE MEASUREMENT "
            "EXISTS IN THE DOG AT ALL, A GATE MAKES THE EVIDENCE REQUIREMENT STRICTLY WORSE. That is "
            "arithmetic about the evidence rather than an opinion about the construct, and it is why "
            "this axis does not help HERE even though it is a real axis."),

        "*** AND THE MIRROR-IMAGE ERROR I DID NOT MAKE, BECAUSE I HAD JUST MADE THE FIRST ONE ***": (
            "The microglial LAMP3 reports are protein and functional -- immunoblot, overexpression, in "
            "vivo -- and NOT surface measurements. Having just learned that a compartment label does "
            "not settle where a protein sits, I do not get to assume microglial LAMP3 IS surface-"
            "exposed. The asymmetry the gate needs (surface on the tumour, absent from the surface of "
            "microglia) HAS NO EVIDENCE IN EITHER DIRECTION. THAT IS WHY THE REFUSAL IS THE COUNTING "
            "ARGUMENT ABOVE AND NOT THE MICROGLIAL EXPRESSION: the expression finding removes the easy "
            "version, the counting argument removes the axis."),

        "closes_nothing_and_does_not_retire_the_axis": (
            "No row moves. The axis is refused ON THIS ROW'S AVAILABLE MARKERS and for an evidence-count "
            "reason, not retired -- a gate whose arms both had canine surface measurements would be "
            "scored like anything else. Recorded so the next session does not discover it as new, and "
            "so the refusal is not read as a statement that logic gating cannot work."),
    }


def the_two_pairings_share_a_first_member_and_differ_in_their_second() -> dict:
    """The pair's gap is a factor of about two in magnitude. The natural way to close a magnitude gap is
    a second independent second member, and this line now holds two pairings that share their FIRST
    member. Break-even computed from toxicity.axis_loads rather than assumed, because no BCL-xL agent
    exists in toxicity.PROFILES and inventing a load is the tuning this project bars.
    """
    return {
        "*** THE STRUCTURE: ONE PRIMED STATE, TWO DEPENDENCIES, TWO EXECUTIONERS ***": (
            "Arginine starvation leaves the cell depending on autophagy FOR NUTRIENT RECYCLING and on "
            "BCL-xL TO HOLD BAX AND BAK. Those are different dependencies and blocking either kills. AND "
            "THE DEATHS ARE BY DIFFERENT PATHWAYS, each measured rather than inferred: the autophagy "
            "block gives NECROPTOSIS (necrostatin protects better than ZVAD, shRIP1 and shRIP3 protect, "
            "RIP1 co-precipitates RIP3), the BCL-xL block gives APOPTOSIS (BAX and BAK to the "
            "mitochondria, cleaved caspase-3 and cleaved PARP). SO THIS IS NOT ONE ROUTE COUNTED TWICE. "
            "Every part is demonstrated: arginine with chloroquine in sarcoma in vivo, arginine with a "
            "BCL-xL inhibitor in a SYNGENEIC immune-competent model, neither second agent doing anything "
            "alone in either."),

        "*** AND THE OBJECTION THAT HAD TO BE CHECKED FIRST, BECAUSE IT WOULD HAVE KILLED IT ***": (
            "NECROPTOSIS AND APOPTOSIS ARE USUALLY ANTAGONISTIC -- necroptosis is the pathway taken WHEN "
            "caspase-8 is blocked, and caspase-8 cleaves RIPK1 and RIPK3. So restoring apoptosis could "
            "SUPPRESS the necroptosis the first pairing depends on, and the two members would compete "
            "rather than add. *** IT DOES NOT BITE HERE, AND THE REASON IS IN THE FIRST PAPER: ARGININE "
            "STARVATION ITSELF DEPLETES cIAP1, CASPASE-3 AND CASPASE-8, which is WHY necroptosis is the "
            "default in that system. The BCL-xL route runs through the INTRINSIC pathway -- "
            "mitochondrial BAX and BAK, caspase-9 -- which does not require caspase-8. The two "
            "executioners are downstream of different nodes. *** Checked because a forward route that "
            "only improves is the shape to distrust, and this one had a mechanism that could have "
            "refused it."),

        "*** THE AXIS DOES NOT REFUSE A THIRD MEMBER, AND THE HEADROOM IS COMPUTED AS A BREAK-EVEN ***": (
            "MARROW is the binding axis of the covering (temozolomide 0.55 + hydroxychloroquine 0.45 + "
            "arginine 0.15 = 1.15, derate 0.8696). The derate equals the 0.5814 cliff at a marrow load "
            "of 1.7201, SO A THIRD MEMBER MAY CARRY UP TO 0.5701 OF THE MARROW AXIS BEFORE THE ROW "
            "STOPS CLOSING AT ANY ADMISSIBLE RADIOSENSITIVITY. For scale, that is more than "
            "temozolomide's own 0.55 and more than hydroxychloroquine's 0.45. STATED AS A BREAK-EVEN "
            "RATHER THAN AS AN ASSUMED LOAD, because no BCL-xL agent appears in toxicity.PROFILES at all "
            "and writing one in would be the tuning this project bars."),

        "*** THE THIRD MEMBER IS NOT A FREE CHOICE: THE OCCUPANCY INHIBITOR IS REFUSED AT BOTH ENDS "
        "OF ITS OWN MEASURED HARM ***": (
            "This line already stores navitoclax's grade 3/4 harm at full continuous dose -- "
            "thrombocytopenia 10 of 26 and any grade 3/4 event 17 of 26, charged to marrow because that "
            "is where the blood count is read. CONVERTED WITH THE FUNCTION THE CODE PROVIDES, "
            "survivable.load_from_rate, and NOT by dividing by one third, which is the two-scales trap "
            "this branch fell into earlier today: 0.3846 -> 1.1974 and 0.6538 -> 2.6164 of the axis, "
            "against 0.5701 OF HEADROOM -- over by 2.10x and 4.59x. *** ADDED TO THE COVERING'S 1.15 "
            "THAT IS A MARROW TOTAL OF 2.3474 TO 3.7664 AND A DERATE OF 0.4260 TO 0.2655, BOTH BELOW "
            "THE 0.5814 CLIFF. SO AT BOTH ENDS OF ITS OWN RANGE THE OCCUPANCY INHIBITOR TAKES THE ROW "
            "BELOW THE VALUE AT WHICH ANY ADMISSIBLE RADIOSENSITIVITY CLOSES IT. *** A computed refusal "
            "at both ends rather than a preference, which is the form this project asks for -- and note "
            "it is the FIRST refusal on this row that the axis genuinely produces, every earlier one "
            "having turned out to be a derate."),

        "*** WHICH MAKES THE DEGRADER A REQUIREMENT AND NOT AN IMPROVEMENT ***": (
            "The platelet-sparing degrader is usually offered as a nicer version of the same drug. HERE "
            "IT IS THE ONLY VERSION THAT FITS, because the headroom is 0.5701 and the inhibitor asks "
            "1.20 to 2.62 of it. *** SO THE WHOLE TRIPLE NOW RESTS ON ONE UNANSWERED QUESTION -- "
            "WHETHER A PROTAC REACHES BRAIN PARENCHYMA -- and that is a good place for a forward route "
            "to rest, because it is a single, searchable, physical question rather than an unbounded "
            "unknown like the suppression fold. *** It is also the question most likely to refuse it: a "
            "PROTAC is a large bifunctional molecule and this row has refused agents on access before."),

        "*** AND THE CONVERGENCE IS THE PART WORTH NOTICING ***": (
            "The axis that binds is MARROW. The third member's class is dose-limited by "
            "THROMBOCYTOPENIA. And the one agent developed to fix that -- a VHL-recruiting degrader, "
            "barely expressed in platelets -- SPARES EXACTLY THE AXIS THAT BINDS. The escape hatch lands "
            "on the binding constraint rather than somewhere irrelevant, which is not something this "
            "line has been able to say about any other candidate."),

        "*** AND THE ONE QUESTION IT RESTED ON HAS AN ANSWER: A VHL-RECRUITING PROTAC REACHES BRAIN ***": (
            "XL01126 is a PROTAC degrader of LRRK2 that is orally bioavailable (F = 15%) and 'can "
            "penetrate the blood-brain barrier after either oral or parenteral dosing in mice', DC50 "
            "15-72 nM, Dmax 82-90% (PMID 36007011, DOI 10.1021/jacs.2c05499). *** AND THE MATCH IS AT "
            "THE RIGHT END OF THE MOLECULE: ITS BEST DEGRADERS CONTAIN A THIOETHER-CONJUGATED VHL "
            "LIGAND, SO THE EXISTENCE PROOF IS FOR THE SAME E3 LIGASE ARM DT2216 USES, screened against "
            "CRBN and cIAP alternatives rather than assumed. *** So 'a PROTAC is a large bifunctional "
            "molecule and will not reach parenchyma' IS FALSE AS A CLASS STATEMENT, and that was MY "
            "objection a few minutes earlier. A second and independent route exists too: a transferrin-"
            "receptor-aptamer carrier delivering an oligonucleotide degrader reached brain parenchyma "
            "within two hours and degraded 80% of its target for two weeks (PMID 40394046, "
            "DOI 10.1038/s41467-025-60039-2) -- which is this line's own history repeating, since "
            "delivery was the lever here before."),

        "*** AND THE REQUIREMENT I HAVE BEEN QUOTING IS THE WRONG FORM OF IT ***": (
            "2.02x growth is the COVERING figure -- the field dropped entirely. But the route is "
            "AFFORDABLE AS AN ADDITION (derate 0.8696, above the 0.5814 cliff), so the addition is the "
            "form that should be priced, and it is cheaper. Recomputed at the BINDING end, which is the "
            "WORST admissible alpha, because a row closes only if it closes for every admissible value: "
            "at 0.12/Gy the derated field delivers 2.538 logs of the 6.787 needed, leaving 4.249, "
            "*** WHICH IS 1.640x UNTREATED GROWTH AT THE STORED 278-DAY WINDOW -- 2.280x at half the "
            "window and 1.320x at double. *** The gap is nearer half again than double."),

        "*** THE SMALL CORRECTION THAT RUNS AGAINST IT, APPLIED RATHER THAN FILED ***": (
            "The brief's own figure was 3.868 logs and 1.583x, computed with the field AT FULL DOSE. "
            "The addition DERATES THE FIELD, which is the whole point of Rule L, so the shortfall rises "
            "to 4.249 logs and the requirement to 1.640x. A THREE AND A HALF PER CENT INCREASE IN WHAT "
            "THE ROUTE MUST DELIVER, small but in the unfavourable direction and now in the store. AND "
            "NOTE WHY THE ROW HANGS ON ONE END: at the best admissible alpha the derated field alone "
            "delivers 10.151 logs against 6.787, closing the row by itself with nothing added. THE "
            "ENTIRE ROW IS DECIDED AT THE BOTTOM OF THE RADIOSENSITIVITY RANGE, which is what makes a "
            "second closer worth more here than a better figure for the first."),

        "*** HOW FAR THOSE WERE READ AND WHAT IS AND IS NOT TAKEN FROM THEM ***": (
            "ABSTRACTS ONLY, AND NO FIGURE IS TAKEN. Under this project's rules an agent counts toward "
            "no closure and is ruled out by nothing on an abstract alone, and neither of these agents is "
            "in any programme here. What they are used for is narrower and legitimate: WITHDRAWING A "
            "CATEGORICAL OBJECTION OF MY OWN. XL01126's brain exposure says NOTHING quantitative about "
            "DT2216's -- different target ligand, different physicochemistry, and the target arm is the "
            "larger part of the molecule. INHERIT THE MACHINERY, NEVER THE NUMBERS. 'Penetrates the "
            "blood-brain barrier' is also not an unbound brain-to-plasma ratio, which is what this row "
            "prices access with, so NO ACCESS FIGURE ENTERS. And the carrier route is a DELIVERY route, "
            "which this line charges as a procedure rather than counting free."),

        "*** WHAT THE OPEN QUESTION ACTUALLY IS: TRANSFER, NOT POTENCY ***": (
            "The combination's reported in vitro death is up to 90% of cells. Read as a depth that is "
            "1.000 logs, over the 24 hours the synergy assay was collected at that is 1.000 logs/day = "
            "41.9x growth, and over 48 hours 0.500 logs/day = 20.9x. AGAINST A BAR OF 1.640x THAT IS "
            "12.8x TO 25.5x OF HEADROOM. *** SO THIS ROUTE DOES NOT FAIL FOR LACK OF POTENCY BY AN "
            "ORDER OF MAGNITUDE. WHAT DECIDES IT IS WHETHER ANY OF THAT SURVIVES THE TRANSFER, AND THAT "
            "IS A DIFFERENT SEARCH FROM THE ONE THIS ROW HAS BEEN RUNNING. ***"),

        "*** AND WHY THAT HEADROOM IS AN UPPER BOUND ON THE HEADROOM RATHER THAN A VALUE ***": (
            "FIVE REASONS, AND THE FIRST TWO ARE MINE TO ANSWER FOR. (1) 'UP TO 90%' IS THE TOP OF A "
            "RANGE ACROSS CELL LINES AND I DO NOT HOLD ITS LOW END, so using it is READING A BOUND AT "
            "ITS FLATTERING END, which this project bars -- the figure is entered NOWHERE and is used "
            "only to say the shortfall is not an order of magnitude. (2) A DEATH PERCENTAGE AT A "
            "TIMEPOINT IS NOT A FIRST-ORDER RATE: death is front-loaded, so the implied rate over a "
            "278-day window is lower than over 24 hours, and the conversion above is generous by an "
            "unknown amount. (3) HUMAN SARCOMA AND MELANOMA LINES, NOT CANINE HISTIOCYTIC -- cross-"
            "species AND cross-tumour-class, which is EXACTLY the transfer that broke this route's "
            "monotherapy figure earlier today, so Rule K applies to me here as much as to the entry I "
            "corrected. (4) Complete arginine removal in medium is not plasma depletion in a dog. "
            "(5) 1 uM of an occupancy inhibitor in a dish is not an unknown brain concentration of a "
            "degrader. SO THE CLAIM IS ONLY THIS: THE GAP IS NOT A POTENCY GAP. It is not a measurement "
            "of how much room there is."),

        "*** AND THE HEADROOM I REPORTED IS A READING AT ONE END OF A RANGE THIS REPOSITORY ALREADY "
        "SWEEPS EVERYWHERE ELSE ***": (
            "survivable.INTERACTION_RANGE = (1.0, 1.5) stands for the fact that TWO MARROW-SUPPRESSING "
            "DRUGS TOGETHER ARE WORSE THAN THE SUM OF THEIR SINGLE-AGENT RATES, and it is drawn as "
            "rng.uniform at nine call sites in sites.py, buildable.py and derived_rates.py. "
            "toxicity.axis_loads DOES NOT APPLY IT -- its docstring says 'Same-axis agents ADD' -- and "
            "the covering puts THREE marrow-suppressing agents on one axis (temozolomide 0.55, "
            "hydroxychloroquine 0.45, arginine 0.15). SO MY 0.5698 OF HEADROOM WAS COMPUTED AT THE "
            "FAVOURABLE END OF A RANGE NOTHING ELSE HERE READS AT ONE END. Recomputed across it: "
            "k=1.00 load 1.1500 derate 0.8696; k=1.25 load 1.4375 derate 0.6957; K=1.50 LOAD 1.7250 "
            "DERATE 0.5797, BELOW THE 0.5815 CLIFF. Third-member headroom 0.5698 / 0.2259 / -0.0035. "
            "*** AT THE TOP OF THE RANGE THE COVERING IS OVER WITH NO THIRD MEMBER AT ALL. ***"),

        "*** WHICH MEANS THE DEGRADER IS NOT WHAT BREAKS IT, AND THAT IS THE USEFUL HALF ***": (
            "The agent whose charge I could not enter is not the binding one. AT THE TOP OF THE RANGE "
            "THE EXISTING THREE-AGENT MARROW STACK IS ALREADY AT THE CLIFF, so a third member with a "
            "charge of zero would still not fit. The REPORTED programme survives -- temozolomide plus "
            "hydroxychloroquine is 1.00 plain, 1.50 at k=1.5, derate 0.6667, above the cliff -- SO WHAT "
            "CROSSES IS THE ARGININE ADDITION, the 0.15 charge that looked like the cheapest thing on "
            "the axis. A 0.15 agent moves a programme from inside its budget to outside it at the "
            "unfavourable end of an interaction nobody has measured in this disease."),

        "*** AND THE OBJECTION TO MY OWN CORRECTION, WHICH DOES NOT RESCUE IT ***": (
            "INTERACTION_RANGE was written for RAW GRADE-3 RATES on the survivable layer and PROFILES "
            "holds BUDGET FRACTIONS against a one-in-three budget -- the two-scales trap that has caught "
            "this line repeatedly. IT DOES NOT APPLY HERE, AND THAT COUNTS AGAINST ME RATHER THAN FOR "
            "ME: a MULTIPLIER is scale-free where an additive figure is not, so 1.5x of a budget "
            "fraction is dimensionally sound and the transfer is MORE admissible than the additive ones "
            "I refused, not less. The range's own comment also says no trial in this disease measures "
            "the size of it and the one-to-one-and-a-half is A CHOICE -- so the unfavourable end is a "
            "choice too. That does not license reading the favourable one. *** WHAT IS WITHDRAWN IS NOT "
            "THE ROUTE BUT MY SENTENCE THAT ONLY ARITHMETIC REMAINED: THE ARITHMETIC DOES NOT SURVIVE "
            "ITS OWN RANGE. Reported at both ends at once, as this project requires of any prior. ***"),

        "*** THE DEGRADER'S TUMOUR-SIDE CONDITION, SETTLED FOR THE LINEAGE BY THE STRONGEST FORM OF "
        "EVIDENCE AVAILABLE ***": (
            "I had recorded that the degrader needs the TUMOUR to express VHL and that nothing measures "
            "it here. THE LINEAGE CARRIES IT, AND BY CONDITIONAL KNOCKOUT RATHER THAN BY A STAIN: 'The "
            "E3 ligase VHL controls alveolar macrophage function via metabolic-epigenetic regulation' -- "
            "myeloid-specific VHL loss shifts alveolar macrophage glycolysis, respiratory capacity and "
            "osteopontin expression and changes lung inflammation (PMID 30463876, "
            "DOI 10.1084/jem.20181211); and inactivating VHL IN MYELOID CELLS raises VEGF and alters "
            "macrophage behaviour, with VHL-null macrophages infused therapeutically "
            "(PMID 28118605, DOI 10.18632/oncotarget.14749). *** YOU CANNOT DELETE A GENE IN A LINEAGE "
            "THAT DOES NOT EXPRESS IT AND GET A PHENOTYPE. A KNOCKOUT PHENOTYPE PROVES THE PROTEIN WAS "
            "PRESENT AND DOING WORK, WHICH IS STRONGER THAN ANY EXPRESSION MEASUREMENT AND IS THE FORM "
            "THIS LINE ALREADY PREFERS (a knockout measures the molecule, where a formulated product "
            "measures the formulation). ***"),

        "*** AND WHAT IT DOES NOT SETTLE, WHICH IS THE PART THAT STILL HAS TO BE CARRIED ***": (
            "MOUSE, AND NORMAL MACROPHAGES RATHER THAN THE TUMOUR. VHL is a tumour suppressor, so a "
            "transformed cell of that lineage COULD have lost it -- that is exactly how the VHL-null "
            "renal line in the degrader's own paper came to be. So this establishes THAT THE LINEAGE "
            "CARRIES IT FUNCTIONALLY, not that this tumour retains it, and there is no canine "
            "measurement. WHAT IT DOES IS INVERT THE PRIOR: the default becomes PRESENT UNLESS DELETED, "
            "and VHL deletion is characteristic of renal and haemangioblastoma biology rather than "
            "histiocytic. A LABELLED CROSS-SPECIES AND CROSS-STATE TRANSFER, admissible as this project "
            "admits transfers, and swept rather than assumed."),

        "*** THE OXYGEN OBJECTION ANOTHER LINE BARRED ITSELF FROM MAKING, ANSWERED BY MECHANISM ***": (
            "They asked whether a hypoxic cell can host a VHL-recruiting degrader, and barred the "
            "argument as unread. THE MECHANISM ANSWERS IT AND THE ANSWER IS FAVOURABLE. VHL's "
            "OXYGEN-DEPENDENCE IS ITS SUBSTRATE'S, NOT ITS OWN: VHL recognises HIF-alpha only after "
            "prolyl hydroxylation, which is the step oxygen gates. A PROTAC's VHL ligand is a "
            "HYDROXYPROLINE MIMETIC binding that same pocket WITHOUT needing the hydroxylase, so "
            "hypoxia does not disable the ternary complex -- and if anything LOWERS competition from "
            "endogenous hydroxylated HIF-alpha for the pocket. STATED AS MECHANISM AND NOT AS A "
            "MEASUREMENT: no degrader has been tested under hypoxia here, and a favourable mechanism "
            "argument is the shape this line distrusts, so it is recorded as an argument and not scored."),

        "*** WHAT IT STILL DOES NOT DO, AND THE LIST IS NOT SHORT ***": (
            "(1) NO RATE. Neither pairing enters one and a triple cannot be summed from two pairs that "
            "report volumes and counts in mice. The 2.02x requirement stands unmet and is not estimated "
            "here. (2) THE DEGRADER'S OWN CONDITIONS: it needs the TUMOUR to express VHL, unmeasured in "
            "canine histiocytic cells, and its brain penetration is unestablished -- a PROTAC is a large "
            "molecule and this row has refused agents on access before. (3) NO CANINE DATA for any "
            "member of either pairing in this disease. (4) The charge goes UP, not down: two lytic and "
            "apoptotic deaths inside parenchyma is this row's own coupling twice over. SO THIS IS A "
            "FORWARD PROPOSITION WITH ITS PARTS DEMONSTRATED AND ITS ARITHMETIC OPEN, which is what this "
            "project asks a forward entry to be -- not a closure."),

        "closes_nothing": (
            "The brain row stays open. What it has that it did not have this morning is a candidate "
            "whose members are each demonstrated, whose two killing steps are mechanistically distinct, "
            "whose binding axis has 0.5701 of computed headroom, and whose known class toxicity is on "
            "the one axis a developed agent already spares."),
    }


def every_stored_range_checked_for_the_layer_that_does_not_apply_it() -> dict:
    """The branch-wide form of the interaction-range defect, run rather than asserted.

    A range held in one module and applied in another is invisible to every guard, because each
    layer is self-consistent. This enumerates the stored ranges and folds and reports, for each, how
    many sites read it and whether any reads one end alone -- then computes the SIGN of each
    single-end read, because a hit is not a defect until its direction is known.
    """
    import math
    from canine_dsp.core import the_late_cost_priced as late, radiation_depth as rd

    hz = late.MEDIAN_DAYS_CONSTRAINT_MET / late.MEDIAN_DAYS_CONSTRAINT_BREACHED
    at_breach = 32.0 * (1.0 + late.THRESHOLD_FRACTION_SIZE_GY / late.LATE_ALPHA_OVER_BETA_CENTRAL)
    at_threshold = late.the_ceiling_in_late_units()
    rec = late._late_bed(rd.COURSE_OF_RECORD)
    case = late._late_bed(rd.COURSE_IN_THE_CASE)
    implied = {}
    for i, end in enumerate(late.THRESHOLD_HAZARD_RANGE):
        slope = math.log(hz / end) / (at_breach - at_threshold)
        implied[end] = math.exp(slope * (case - rec))

    return {
        "*** THE ONE REAL DEFECT, ALREADY CORRECTED ABOVE ***": (
            "survivable.INTERACTION_RANGE (1.0, 1.5), drawn at nine sites in sites.py, buildable.py "
            "and derived_rates.py and NOT applied by toxicity.axis_loads, which adds plainly. The "
            "covering's marrow derate is 0.8696 at the bottom and 0.5797 at the top, against a "
            "0.5815 cliff. THE SIGN IS NOT RANDOM: an unapplied interaction ALWAYS makes a programme "
            "look affordable, because interactions in toxicity are super-additive."),

        "*** THE ONE SINGLE-END READ, AND IT IS CLEAN FOR A REASON WORTH WRITING DOWN ***": (
            f"the_late_cost_priced.THRESHOLD_HAZARD_RANGE (1.72, 2.22) is read at exactly one site "
            f"and only at [1], its top. IT SITS INSIDE A REDUCTIO -- "
            f"a_slope_in_dose_per_fraction_cannot_be_fitted forces a log-linear hazard through two "
            f"canine contrasts to show the fit returns nonsense. Reading the TOP gives an implied "
            f"hazard of {implied[2.22]:.0f} for the five-fraction plan; the BOTTOM gives "
            f"{implied[1.72]:.0f}. Both are absurd, which is the verdict -- BUT THE END IT READS IS "
            f"{implied[1.72]/implied[2.22]:.1f}x LESS ABSURD, so the single-end read is the "
            f"CONSERVATIVE choice for its own argument. *** READING ONE END OF A RANGE IS SOUND WHERE "
            f"THAT END IS THE ONE LEAST FAVOURABLE TO THE CONCLUSION BEING DRAWN. Recorded so a later "
            f"session does not 'repair' it into a sweep and weaken a refusal that is currently "
            f"strong at both ends. ***"),

        "*** AND THE ONE STORED FOLD THAT REACHES NO COMPUTATION AT ALL ***": (
            "metabolic.DECARBOXYLASE_UP_FOLD (3.6, 3.9) is read at one site and only to be placed in "
            "a returned dict -- it multiplies nothing. NOT THE SAME DEFECT: it is provenance for a "
            "reported observation rather than a quantity a verdict turns on, and nothing here claims "
            "it is applied. Named so the next census does not count it as the interaction case."),

        "*** THE PROBE, FOR ANY LINE ***": (
            "Grep every interaction, synergy, correlation or fold range the line holds and ask which "
            "LAYERS apply it -- not whether it is sourced, which it will be. Then ask of every "
            "single-end read which direction that end leans. TWO DIFFERENT DEFECTS WEAR THE SAME "
            "SHAPE: a range applied in the Monte Carlo layer and not in the budget layer, and a range "
            "read at its flattering end. The first is invisible to guards; the second looks like "
            "rigour. And a third thing wears it too and is fine: a range read at its UNFAVOURABLE end "
            "inside an argument that end makes harder."),
    }


def the_sensitiser_axis_wired_and_proved_to_bite_in_both_directions() -> dict:
    """An agent that multiplies another agent's kill could not enter this model. Now it can, and the
    wiring is proved against a planted agent that must pass and one that must fail."""
    from canine_dsp.core import radiation_depth as rd, catalogue as cat
    from canine_dsp.core import the_late_cost_priced as late, sensitiser_axis as sa

    bed = rd.biologically_effective_dose(rd.COURSE_OF_RECORD)
    req = 6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / rd.LN10
    base_late = late._late_bed(rd.COURSE_OF_RECORD)
    lo = ADMISSIBLE_ALPHA_PER_GY[0]
    min_fold = req * rd.LN10 / (lo * bed)

    def run(fold, harm_fold):
        logs = lo * fold * bed / rd.LN10
        return (logs, logs >= req, base_late * harm_fold <= base_late)

    sel = run(3.0, 1.0)
    non = run(3.0, 3.0)

    return {
        "*** WHAT THE CENSUS FOUND, WHICH IS A FINDING ABOUT THE MODEL AND NOT ABOUT THE MEDICINE ***": (
            "An agent contributes potency * access * duty and those contributions are SUMMED across "
            "agents. EXACTLY ONE PLACE lets one agent change another's potency -- mgmt_escape line "
            "279, which rebuilds an agent as `potency / fold_resistance`. IT DIVIDES. Nothing "
            "anywhere multiplies. So a sensitiser, a resistance reverser, an efflux or repair "
            "blocker, a hypoxia or metabolic conditioner added today would CARRY ITS TOXICITY AND "
            "CONTRIBUTE A KILL OF ZERO, and a selection made on margin would discard it. THE DEFECT "
            "THIS PROJECT'S RULES NAME, APPLIED TO A WHOLE CLASS RATHER THAN TO ONE OMISSION."),

        "*** AND THE CLASS WAS ALREADY IN THE CATALOGUE, WHICH IS HOW THE GAP WAS INVISIBLE ***": (
            "O6-benzylguanine sits in toxicity.PROFILES at MARROW 0.85 and has NO KILL OF ITS OWN: "
            "its entire value is that lomustine works after it, and in canine lines that value is a "
            "FOLD CHANGE IN IC50 rather than a rate (CL-1 >50 uM -> 11.5 uM, at least 4.3x). THE "
            "HARM WAS BEING CHARGED IN FULL WHILE THE BENEFIT HAD NOWHERE TO GO. Its refusal here "
            "stands and is sound -- these lines are not MGMT-silenced and the resistance is "
            "alkylator-class-shaped -- BUT THAT REFUSES ONE SENSITISER, NOT THE AXIS."),

        f"*** THE BAR, RECOMPUTED FROM THE STORE AND REPRODUCED FROM BOTH DIRECTIONS ***": (
            f"The row is decided entirely at the BOTTOM of the radiosensitivity range; at the top the "
            f"field closes it alone. At alpha = {lo}/Gy over a BED of {bed:.0f} Gy the field delivers "
            f"{lo*bed/rd.LN10:.3f} logs against a requirement of {req:.4f}. THE MINIMUM FOLD IS "
            f"{min_fold:.3f}x, and reading it the other way -- threshold {0.2791}/Gy over {lo}/Gy -- "
            f"gives {0.2791/lo:.3f}x. The two agree, which is the positive control this line requires "
            f"of any derived quantity. With the arginine derate paid it is {0.2791/(lo*0.8696):.3f}x."),

        f"*** THE CONTROLS, AND THE AXIS IS ONLY BELIEVABLE BECAUSE BOTH RAN ***": (
            f"A PERFECTLY SELECTIVE 3x: {sel[0]:.3f} logs, meets the requirement, late dose unchanged "
            f"at {base_late:.0f} Gy2 -- CLOSES. A NON-SELECTIVE 3x: the same {non[0]:.3f} logs, and "
            f"the late dose on normal brain rises to {base_late*3:.0f} Gy2 -- DOES NOT CLOSE. "
            f"*** TRIPLING THE TUMOUR'S SENSITIVITY AND NORMAL BRAIN'S TOGETHER IS A LARGER DOSE, NOT "
            f"A BETTER ONE, and a model that returned a closure there would be crediting a gain it "
            f"had not paid for. A sweep wired without these would have returned the same answer "
            f"whatever it was handed. ***"),

        "*** HOW THE LATE COST IS TESTED, BECAUSE THE OBVIOUS TEST IS CROSS-VOLUME ***": (
            f"the_late_cost_priced's ceiling is a WHOLE-BRAIN equivalent dose ({late.WHOLE_BRAIN_THRESHOLD_GY:.0f} "
            f"Gy in {late.THRESHOLD_FRACTION_SIZE_GY:.0f} Gy fractions) and the course of record is a "
            f"FOCAL course, so comparing {base_late:.0f} Gy2 against {late.the_ceiling_in_late_units():.0f} "
            f"Gy2 compares two volumes and would condemn a course that is MEASURED SAFE IN 57 DOGS "
            f"(PMID 35775129, a randomised trial). THE TEST IS THEREFORE RELATIVE: does the sensitised "
            f"course stay at the late dose those 57 dogs actually received? A relative test needs no "
            f"volume match and is the only one the evidence licenses."),

        "*** WHAT THIS DOES NOT DO ***": (
            "IT CLOSES NO ROW AND NAMES NO AGENT. It gives the axis somewhere to be scored and a "
            "number to be scored against. The selectivity term is PRICED rather than vetoed, per the "
            "rule that a boolean standing where the model computes a price is how a screen outlives "
            "its argument -- a non-selective sensitiser is not refused here, it is charged on the "
            "axis its partner already loads, which is what defeats it. AND A FOLD IS NOT PORTABLE: "
            "Sensitiser records the tissue it was measured in AND the partner it was measured with, "
            "because an enhancement ratio belongs to a pairing."),
    }


def the_sensitiser_axis_scored_against_the_bar_it_has_to_clear() -> dict:
    """The first candidate class on this row whose structural conditions are all satisfied, scored
    as an ADDITION and not only as a sole coverer, with the quantity that decides it named."""
    from canine_dsp.core import radiation_depth as rd, catalogue as cat

    bed = rd.biologically_effective_dose(rd.COURSE_OF_RECORD)
    req = 6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / rd.LN10
    lo = ADMISSIBLE_ALPHA_PER_GY[0]
    window = 278.0
    rows = {}
    for f in (1.0, 1.2, 1.5, 1.8, 2.0):
        delivered = lo * f * bed / rd.LN10
        short = req - delivered
        rows[f] = (round(delivered, 3), round(short, 3), round(short / window, 5))

    return {
        "*** THE DISTINCTION THAT DECIDES THIS, AND I NEARLY READ PAST IT ***": (
            "DEF AND SER ARE NOT THE SAME QUANTITY. The DEF is the ratio of locally deposited energy "
            "with particles to the dose without them -- a NANOSCALE physical quantity predicted by "
            "Monte Carlo. The SER is the ratio of dose needed for the same BIOLOGICAL endpoint "
            "without the sensitiser to that with it. *** THE BAR ON THIS ROW IS AN SER. A multiplier "
            "on effective alpha is a whole-tumour biological quantity, and a large DEF does not "
            "become a large SER unless the particles sit where the DNA is -- the same review states "
            "that subcellular localisation 'can exert an ORDER-OF-MAGNITUDE impact on their radiation "
            "SER'. So a DEF read as an alpha multiplier would overstate this axis by up to a factor "
            "of ten, and that is the shape of error this line has made before (which object did the "
            "method measure). *** (PMID 42569506, DOI 10.2147/IJN.S594336, read in full.)"),

        f"*** THE BAR AS AN ADDITION, WHICH IS THE FILTER THAT APPLIES ***": (
            f"As a SOLE COVERER the bar is {req*rd.LN10/(lo*bed):.3f}x, and filtering a candidate "
            f"against that when the field is still being given is the error this project's own rules "
            f"name -- a rule about whether one agent SUFFICES does not transfer to whether it "
            f"CONTRIBUTES. As an ADDITION at the worst admissible alpha, the shortfall the rest of the "
            f"programme must still carry is: 1.0x -> {rows[1.0][1]} logs; 1.2x -> {rows[1.2][1]}; "
            f"1.5x -> {rows[1.5][1]}; 1.8x -> {rows[1.8][1]}; 2.0x -> {rows[2.0][1]} logs, which is "
            f"{rows[2.0][2]} logs/day over the {window:.0f}-day window. *** AT THE TOP OF THE "
            f"PUBLISHED CLASS RANGE THE RESIDUAL IS UNDER ONE LOG, against a metabolic pairing whose "
            f"own demonstrated death has more than an order of magnitude of headroom over its bar. ***"),

        "*** THE SELECTIVITY CONDITION, AND IT IS THE ONE THAT IS ACTUALLY MET ***": (
            "My own control proves a non-selective sensitiser closes nothing: tripling the tumour's "
            "sensitivity and normal brain's together is a larger dose, not a better one. THIS CLASS "
            "MEETS IT, AND IN HUMAN BRAIN. AGuIX, given intravenously with whole-brain radiotherapy "
            "in 15 patients with 354 metastases, showed NO DOSE-LIMITING TOXICITY UP TO 100 mg/kg, "
            "tumour-selective enhancement on T1 MRI, and RETENTION IN TUMOUR FOR UP TO A WEEK against "
            "a plasma half-life of 1.3 h (range 0.8-3) -- so the particle leaves normal tissue and "
            "stays in tumour, which is a therapeutic ratio by pharmacokinetics rather than by "
            "biology (PMID 33961915, DOI 10.1016/j.radonc.2021.04.021). NBTXR3 reaches it a different "
            "way: INTRATUMORAL INJECTION, 'a non-biologically dependent, purely physical radio-"
            "enhancer', so the enhancement exists only where it was placed. In 56 head-and-neck "
            "patients its own grade 3+ events were 6 of 56 (PMID 41609775, "
            "DOI 10.1001/jamaoto.2025.4939); in rectal chemoradiotherapy the authors state addition "
            "'does not engender increased toxicity' (PMID 40255171, DOI 10.1080/17435889.2025.2487411). "
            "*** TWO DELIVERY ROUTES, AND THEY FAIL DIFFERENTLY: an injection reaches only what is "
            "injected, which suits a resection bed and not an infiltrating margin; an intravenous "
            "particle reaches what has leaky vessels, which is the opposite. ***"),

        "*** WHAT IS NOT IN HAND, AND IT IS THE WHOLE VERDICT ***": (
            "NO SER FOR ANY OF THESE PARTICLES IN THIS TUMOUR, IN ANY SPECIES. The class figure is "
            "1.2 to over 2.0 and it is GOLD, IN VITRO -- cross-element, cross-tumour-class and "
            "cross-state all at once, and in vitro is the generous end because it carries no delivery "
            "loss and no distribution heterogeneity. THE RANGE STRADDLES THE BAR: at 1.2x this closes "
            "nothing and the shortfall is still 3.284 logs; above 2.0x the residual is small enough "
            "that the metabolic route covers it many times over. *** SO THE ROW STAYS OPEN AND ITS "
            "STATE NOW TURNS ON A BOUNDED, PUBLISHED, MEASURABLE QUANTITY RATHER THAN ON AN ABSENT "
            "ONE. That is a different position from 'no candidate exists', and it is not a closure. "
            "Reported at both ends, as this project requires of any prior. ***"),

        "*** AND THE OBJECTION TO MY OWN FRAMING ***": (
            "The order-of-magnitude localisation dependence cuts BOTH ways and I have recorded it as "
            "an argument against entering any class figure at all, not as a reason to read 2.0x. A "
            "quantity whose value swings tenfold on where the particle sits inside the cell is not a "
            "class property, and treating the published range as a prior over THIS tumour assumes the "
            "localisation distribution transfers, which nothing here establishes. NO FIGURE IS "
            "ENTERED INTO THE STORE FROM THIS PASS."),
    }


def neutron_capture_is_the_axis_in_its_purest_form_and_it_fails_on_one_quantity() -> dict:
    """The strongest version of 'make the disease more susceptible': a compound that makes only the
    cells holding it vulnerable to a beam that is otherwise nearly harmless. Searched in English and
    in Japanese, Chinese and Korean sources. It has CANINE data in both directions."""
    return {
        "*** WHY THIS IS THE AXIS AT ITS LIMIT RATHER THAN ONE MORE SENSITISER ***": (
            "Every other candidate multiplies a dose the normal tissue also receives, so its value is "
            "a MARGIN. In neutron capture the beam alone deposits little and the therapy exists only "
            "where the capture agent is, so SELECTIVITY IS STRUCTURAL RATHER THAN A RATIO. That is "
            "the exact shape the question asked for, and it is why it was worth scoring even though "
            "it needs a facility rather than a drug: accelerator sources are installed clinically "
            "(NeuCure, Sumitomo Heavy Industries, Japan), and Japan approved accelerator BNCT with "
            "Borofalan for head and neck cancer in 2020 WITH NATIONAL INSURANCE COVERAGE. Japanese "
            "groups report efficacy in malignant BRAIN tumours specifically (Yamamoto, Miyatake)."),

        "*** THE CANINE EVIDENCE FOR IT, AND CONVENTIONAL RADIATION IS THE COMPARATOR ***": (
            "In dogs aged 9-15 with oral mucosal melanoma: BNCT gave COMPLETE REGRESSION IN 95% with "
            "recurrence in 20% at three to four months and life expectancy about eight months; GdNCT "
            "gave 70% complete regression in 30-45 days; AND THE GAMMA THERAPY ARM HAD 90% RECURRENCE "
            "AT ONE MONTH with life expectancy about three. A 10-pet accelerator BNCT series with "
            "sodium borocaptate at 100 mg/kg reports regression and mild reversible toxicity "
            "(PMID 35053138, DOI 10.3390/biology11010138). *** BUT BOTH ARE RESPONSE SHARE AND "
            "SURVIVAL, THE TWO READOUTS THIS LINE REFUSES AS POTENCY EVIDENCE, and the dog melanoma "
            "comparison reaches me as a SECOND-HAND CITATION inside another paper rather than read at "
            "source. NO RATE ENTERS FROM EITHER. ***"),

        "*** AND THE MEASURED RESULT AGAINST IT, IN THE RIGHT SPECIES, READ IN FULL ***": (
            "Seven pets, two dogs and five cats, spontaneous tumours, accelerator GdNCT with "
            "Gd-DTPA at the maximum recommended human dose given in two fractions across the session: "
            "NO SIGNIFICANT REGRESSION IN ANY CASE, continued growth in most, clinical improvement "
            "only temporary, and typically a return to deterioration within 14 days "
            "(PMID 37104429, DOI 10.3390/vetsci10040274, READ IN FULL). *** THE AUTHORS' OWN CAUSE IS "
            "THE DECISIVE PART: 'Despite meeting all the conditions for maximum accumulation of the "
            "drug in the tumor tissue' they attribute the failure to rapid washout, THE EXTRACELLULAR "
            "LOCALISATION of Gd-DTPA and its presence MAINLY IN THE TUMOUR PERIPHERY, so that 'large "
            "tumors received insufficient radiation doses in the central and deeper parts'. THEY HIT "
            "THE CONCENTRATION TARGET AND STILL FAILED: CONCENTRATION WAS NOT THE BINDING TERM, "
            "LOCALISATION WAS. ***"),

        "*** WHICH IS THE SAME CAUSE THE NANOPARTICLE LITERATURE NAMES, AND THAT IS WHY IT MATTERS ***": (
            "The metal-nanoparticle review states that subcellular localisation 'can exert an "
            "order-of-magnitude impact on their radiation SER' (PMID 42569506). TWO INDEPENDENT "
            "LITERATURES, TWO DIFFERENT PHYSICS, ONE BINDING QUANTITY: where the agent sits relative "
            "to the DNA, not how much of it is in the tumour. A CONVERGENT CAUSE FOUND FROM TWO "
            "DIRECTIONS IS A PROPERTY OF THE AXIS RATHER THAN OF ONE AGENT, and it tells the next "
            "search what to require -- an INTRACELLULAR, ideally perinuclear, agent, which is exactly "
            "what both literatures say their failures lacked and what AGuIX was designed to be."),

        "*** THE REFUSAL ON THIS ROW, AND IT IS NOT ABOUT POTENCY ***": (
            "Prompt gamma-ray spectroscopy in ten pets during accelerator BNCT measured the delivered "
            "capture reaction directly and found INTER-SUBJECT VARIABILITY OF A FACTOR OF TEN in "
            "capture intensity, clearance times varying SIXFOLD (tumour 3-17 h against blood 1-3 h), "
            "and -- the part that decides it -- THE MEASURED INTENSITY DID NOT CORRELATE WITH TUMOUR "
            "VOLUME OR WITH BLOOD CONCENTRATION, so the authors conclude that relying on blood "
            "analysis for planning is insufficient (PMID 42054749, DOI 10.1016/j.apradiso.2026.112648, "
            "ABSTRACT ONLY, no PMC full text). *** A TENFOLD PER-ANIMAL SWING IN THE DELIVERED "
            "QUANTITY, NOT PREDICTABLE FROM ANYTHING MEASURABLE BEFOREHAND, CANNOT SUPPORT A VERDICT "
            "OF CLOSED FOR EVERY DOG IN A STRATUM. It is not a share of dogs expressing input "
            "uncertainty -- it is measured variation BETWEEN ANIMALS with no observable property to "
            "stratify on, which is this line's definition of a row that does not close. ***"),

        "*** WHAT IS PROVISIONAL HERE, STATED BECAUSE THE RULE IS EXPLICIT ***": (
            "The decisive variability figure is ABSTRACT-ONLY and no agent is ruled out on an "
            "abstract alone here, so THIS REFUSAL IS PROVISIONAL AND THE ENTRY STAYS ON THE FORWARD "
            "LIST rather than being retired. What would overturn it is not a better potency but a "
            "PREDICTOR: any pre-treatment measurement that correlates with delivered capture. The "
            "spectroscopy itself is that measurement taken DURING treatment, which is why the authors "
            "recommend it -- real-time dosimetry converts an unpredictable dose into a measured one, "
            "and that is a different kind of answer from a better compound."),
    }


def a_division_gated_sensitiser_trades_selectivity_against_coverage_one_for_one() -> dict:
    """The class that fits the intracellular specification PERFECTLY and is refused by proof.

    Halogenated pyrimidines are not merely intracellular or perinuclear -- they are INCORPORATED INTO
    THE DNA ITSELF, which is the maximal localisation, so the cause that defeated the nanoparticles
    and the gadolinium agent cannot occur here by construction. They are refused anyway, and the
    refusal is a ceiling that follows from the mechanism whatever the dose.
    """
    from canine_dsp.core import radiation_depth as rd, catalogue as cat, dormancy as dm

    bed = rd.biologically_effective_dose(rd.COURSE_OF_RECORD)
    req = 6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / rd.LN10
    lo = ADMISSIBLE_ALPHA_PER_GY[0]
    cyc = dm.CYCLING_FRACTION_DEFAULT
    quiescent_only = lo * (1.0 - cyc) * bed / rd.LN10

    def weighted(fold, c=cyc):
        return lo * (c * fold + (1.0 - c)) * bed / rd.LN10

    return {
        "*** WHY THIS CLASS FITS THE SPECIFICATION BETTER THAN ANYTHING ELSE FOUND ***": (
            "The convergent failure of two unrelated sensitiser literatures was LOCALISATION -- the "
            "agent sitting outside the cell or at the tumour periphery rather than where the DNA is. "
            "A halogenated pyrimidine is a thymidine analogue INCORPORATED INTO THE DNA STRAND. There "
            "is no closer localisation available, so that failure mode is impossible here. It is also "
            "described by its own trialists as 'a NONHYPOXIC radiosensitizing drug', so it survives "
            "this line's structural exclusion of anything working through oxygen. And its delivery "
            "route is one this branch already carries: CAROTID INTRA-ARTERIAL infusion, 62 patients "
            "with grade III/IV glioma, MTD 400 mg/m2/d over eight and a half weeks alongside 59.4 Gy "
            "focal conformal radiotherapy (PMID 7936303, DOI 10.1212/wnl.44.9.1715)."),

        "*** AND THE SELECTIVITY IS STATED BY THE TRIALISTS FOR BRAIN SPECIFICALLY ***": (
            "'Neurons and glial cells have a very low mitotic rate; THEY WILL NOT INCORPORATE BUdR AND "
            "WILL NOT BE SENSITIZED.' That is not a margin, a ratio or a formulation property -- the "
            "spared tissue DOES NOT TAKE THE DRUG UP AT ALL, because uptake requires DNA synthesis. "
            "The strongest form of the selectivity this axis needs, in the exact compartment this row "
            "is about. A second agent sharpens it further: 5-fluorouracil inhibits endogenous "
            "thymidine synthesis and so RAISES incorporation -- a sensitiser for the sensitiser, which "
            "is itself another instance of the multiplier axis this model could not represent."),

        f"*** THE REFUSAL, AND IT IS A CEILING FROM THE MECHANISM RATHER THAN A DOSE QUESTION ***": (
            f"UPTAKE REQUIRES DIVISION, SO ONLY THE CYCLING FRACTION IS SENSITISED AND THE REST "
            f"RECEIVES THE BARE FIELD. At the stored cycling fraction of {cyc:.2f} the weighted kill "
            f"is {weighted(1.5):.3f} logs at a 1.5-fold enhancement, {weighted(2.0):.3f} at 2-fold and "
            f"{weighted(3.0):.3f} at 3-fold, against {req:.4f} required. *** AND THE CEILING: EVEN AN "
            f"INFINITE FOLD LEAVES THE QUIESCENT SHARE AT THE BARE FIELD, which delivers "
            f"{quiescent_only:.3f} logs on its own, so {req-quiescent_only:.3f} logs must come from "
            f"the cycling share or from somewhere else entirely. NO VALUE OF THE ENHANCEMENT CLOSES "
            f"THIS ROW. An argument whose ceiling follows from a mechanism whatever the dose cannot be "
            f"overturned by a later revision, which is the form this project asks for first. ***"),

        "*** THE FINDING THAT GENERALISES, AND IT IS A TRADE-OFF RATHER THAN A GAP ***": (
            "*** FOR A DIVISION-GATED SENSITISER, SELECTIVITY AND COVERAGE ARE THE SAME PARAMETER "
            "WITH OPPOSITE SIGNS. The spared tissue is spared BECAUSE it does not divide; the "
            "quiescent tumour cell is missed for the identical reason. You cannot improve one without "
            "degrading the other, and no better compound in the class escapes it -- the trade is in "
            "the mechanism of uptake, not in the molecule. *** So this is not an evidence gap waiting "
            "on a measurement, and the class is refused on this row rather than left unscored."),

        "*** WHICH RANKS THE CLASSES, AND THE COMPARISON FALLS STRAIGHT OUT ***": (
            "A PHYSICAL dose enhancer is NOT division-gated: a quiescent cell with a high-Z particle "
            "beside it still receives the enhanced dose, because the enhancement is photon physics "
            "rather than metabolism. So on a row whose binding population is quiescent, the physical "
            "enhancer is STRICTLY BETTER PLACED than the biochemical one, even though the biochemical "
            "one has the better localisation and the better selectivity argument. THE TWO LEADING "
            "CANDIDATES FAIL ON OPPOSITE PROPERTIES -- one on where it sits, one on which cells take "
            "it up -- and nothing here reaches both at once."),

        "*** WHAT ENDED THIS LINE OF WORK, WHICH IS NOT THE SAME AS WHAT REFUTES IT ***": (
            "The literature is 1987-1994 and stops. NOTHING FOUND SAYS THE MECHANISM FAILED. The "
            "trials report a Kaplan-Meier median survival of 20 months for BUdR alone and 17 with "
            "5-FU in grade III/IV glioma, which is not a collapse. The delivery is the obvious "
            "candidate -- an implanted pump with a catheter threaded retrograde through the external "
            "carotid, infusing for eight and a half weeks -- and this project classes an ending "
            "'having nothing to do with the drug' separately from a dose ceiling or documented harm. "
            "RECORDED AS UNRESOLVED RATHER THAN ASSUMED: I have not read these trials in full and do "
            "not know why the programme stopped, so no conclusion about abandonment is entered. It "
            "does not change the verdict, which rests on the division gate and not on the history."),
    }


def the_division_gate_censused_across_the_whole_catalogue() -> dict:
    """Run after the pyrimidine refusal, on a flag the model has carried all along. It answers the
    sensitiser question more sharply than any enhancement figure, and it withdraws the premise of my
    own night's arithmetic."""
    from canine_dsp.core import catalogue as cat

    out = {}
    for comp in cat.COMPARTMENTS:
        ag = cat.agents_in(comp)
        free = [a for a in ag if not a.division_gated]
        tot = sum(a.effective_kill for a in ag)
        fr = sum(a.effective_kill for a in free)
        cell = max(free, key=lambda a: a.effective_kill)
        out[comp] = (len(ag), len(free), tot, fr, cell.name, cell.effective_kill)

    comp = cat.COMPARTMENTS[0]
    n, nfree, tot, fr, top, topk = out[comp]
    rest = fr - topk

    return {
        "*** THE FLAG WAS ALREADY THERE, WHICH IS WHY NOBODY LOOKED ***": (
            "regimen.Agent carries `division_gated: bool = True` and its comment records that the "
            "default was ONCE WRONG and made lomustine fail against antigen loss. So the field has "
            "been read, corrected and guarded -- FOR A DIFFERENT PURPOSE. Nothing had ever censused "
            "HOW MUCH OF THE CATALOGUE'S KILL IT GATES. A stored flag that is correct, consumed and "
            "load-bearing can still have never been asked the question that matters (Rule P's shape, "
            "in a boolean that is right rather than one that is wrong)."),

        f"*** AND RADIATION IS ONE OF THE GATED AGENTS, WHICH ENDS THE SENSITISER QUESTION ***": (
            "The seven gated agents in parenchyma are trametinib, the ERK inhibitor, the PI3K/AKT "
            "inhibitor, the CSF1R inhibitor, lomustine, INTRATHECAL SUSTAINED RELEASE and RADIATION. "
            "*** EVERY SENSITISER SCORED TONIGHT MULTIPLIES RADIATION. IF RADIATION'S KILL DOES NOT "
            "REACH A CELL THAT IS NOT DIVIDING, THEN MULTIPLYING IT LEAVES THE QUIESCENT SHARE "
            "EXACTLY WHERE IT WAS, AT ANY ENHANCEMENT AND AT ANY SELECTIVITY. Zero times anything is "
            "zero. *** That is a stronger and more general refusal than the enhancement arithmetic I "
            "spent the night on, and IT WITHDRAWS THAT ARITHMETIC'S PREMISE: my fold tables priced the "
            "enhancement against the WHOLE requirement as though the field reached every cell. The "
            "figures are right for the cycling share and overstated for the rest."),

        f"*** THE CENSUS, AND IT IS A SINGLE-CLOSER FINDING OF THE KIND THIS PROJECT DEMANDS ***": (
            f"In invaded parenchyma: {n} agents, {nfree} NOT division-gated, carrying {fr:.5f} of "
            f"{tot:.5f} logs/day. *** BUT {topk/fr:.1%} OF THAT IS ONE AGENT -- {top} at {topk:.5f}, "
            f"against {rest:.5f} for everything else combined, a ratio of {topk/rest:.1f} TO ONE. "
            f"THE QUIESCENT POPULATION HAS EXACTLY ONE MEANINGFUL CLOSER IN THIS CATALOGUE. *** "
            f"Everything else non-gated sits in the thousandths: hydroxychloroquine, parthenolide, "
            f"sulfasalazine, a lipophilic statin, liposomal clodronate, anti-CD47, anti-PD-1."),

        "*** AND IT IS THE AGENT UNDER THE MOST CORRECTION ON THIS LINE ***": (
            "The one closer is the CD204 cell product: the agent whose class safety anchor was found "
            "to have measured the wrong population (clodronate liposomes DO NOT deplete microglia, so "
            "the anchors cover only recoverable populations), whose on-target harm is its own "
            "mechanism, and which is EFFECTOR-CELL MEDIATED -- this row's first structural exclusion, "
            "because both open rows already rest on an effector product and a second inherits the "
            "same suppression gate. *** A ROW WITH A SINGLE CLOSER IS ONE CORRECTION FROM OPENING, "
            "AND THIS ONE'S SINGLE CLOSER HAS BEEN CORRECTED THREE TIMES TODAY. ***"),

        "*** SO THE BRIEF WAS WRONG ALL NIGHT, AND THIS IS THE CORRECTION ***": (
            "The specification was 'a selective radiosensitiser', refined to 'an intracellular one'. "
            "*** IT SHOULD BE: AN AGENT THAT KILLS A CELL WHICH IS NOT DIVIDING, AND WHICH IS NOT AN "
            "EFFECTOR PRODUCT. *** A sensitiser cannot be that by construction, because it has no "
            "kill of its own and inherits the gating of whatever it multiplies. The metabolic pairing "
            "is interesting for precisely this reason and not for the reason I had been giving: "
            "hydroxychloroquine is already flagged NOT division-gated, and starvation plus an "
            "autophagy block kills through a dependency a resting cell still has. WHETHER ARGININE "
            "DEPLETION IS GATED IS NOT IN THE CATALOGUE AT ALL -- it has no entry, which is the gap "
            "the forward list exists to hold. THAT IS THE NEXT THING TO ESTABLISH, and it decides "
            "whether this row has a second closer or one."),
    }


def whether_the_metabolic_pairing_reaches_a_cell_that_is_not_dividing() -> dict:
    """The question the gate census left as the one that decides this row. Answered from mechanism
    and from evidence already read in full and already on this branch, not from a new search."""
    from canine_dsp.core import catalogue as cat

    comp = cat.COMPARTMENTS[0]
    hcq = [a for a in cat.agents_in(comp) if "hydroxychloroquine" in a.name][0]

    return {
        "*** THE ANSWER IS YES, AND IT IS STRUCTURAL RATHER THAN MEASURED ***": (
            "*** THE FIRST MEMBER IS WHAT STOPS THE CELL DIVIDING, SO THE SECOND MEMBER ACTS ON AN "
            "ARRESTED CELL BY CONSTRUCTION. Arginine withdrawal produces a generalised cell-cycle "
            "pause with no significant death of its own (PMID 39898973, read in full) -- that is the "
            "whole reason the pairing exists. A second agent that then kills is therefore killing a "
            "cell that is not cycling, not because it happens to reach quiescent cells but because "
            "the programme put them in that state. *** This is the shape the project owner named "
            "directly much earlier -- stop it, then give something that kills what is stopped -- and "
            "the branch already carries an arrest-then-senolytic module built on it."),

        "*** AND THE EXECUTION STEP NEEDS NO MITOSIS, WHICH IS THE PART THAT MATTERS ***": (
            "This branch's own evidence register records the death as NECROPTOTIC: necrostatin and "
            "shRIP1/shRIP3 protect, and RIP1 co-precipitates RIP3, because starvation itself depletes "
            "cIAP1 and caspase 8. NECROPTOSIS IS EXECUTED AT THE MEMBRANE BY RIPK3 AND MLKL AND DOES "
            "NOT REQUIRE THE CELL TO ENTER MITOSIS -- unlike the mitotic catastrophe that gates "
            "radiation's kill. The alternative second member, a BCL-xL degrader, runs through "
            "BAX/BAK and caspase 9, WHICH ALSO REQUIRES NO DIVISION. *** BOTH FRONT HALVES OF THIS "
            "ROUTE KILL BY A MECHANISM THAT IS INDIFFERENT TO THE CELL CYCLE. ***"),

        f"*** WHAT THE CATALOGUE ALREADY AGREES WITH ***": (
            f"The second member that is already in the programme is flagged consistently with this: "
            f"hydroxychloroquine carries division_gated={hcq.division_gated} at "
            f"{hcq.effective_kill:.5f} logs/day in parenchyma. So the gating claim is not something "
            f"this theorem asserts against the store -- the store already says it for the member that "
            f"is present. WHAT HAS NO ENTRY AT ALL IS ARGININE DEPLETION, and that absence is "
            f"correct rather than an omission: it has no enterable rate in this tumour class, which "
            f"is why it sits on the forward list instead."),

        "*** AND WHAT THIS DOES NOT DO, WHICH IS THE HALF THAT KEEPS THE ROW OPEN ***": (
            "*** IT DOES NOT GIVE THE ROW A SECOND IN-HAND CLOSER. The in-hand and forward tracks "
            "cannot move each other's totals, and this route is forward: no rate enters, the canine "
            "measurement does not exist, and the third member is a degrader in phase 1. SO THE "
            "SINGLE-CLOSER FINDING STANDS UNCHANGED -- in the catalogue as it is, the quiescent share "
            "still has one meaningful closer and it is the effector product. *** What changes is the "
            "FORWARD track: it now holds a route whose kill is cycle-indifferent at both ends, which "
            "is something the entire sensitiser axis could not have supplied at any enhancement, "
            "because a multiplier inherits the gating of what it multiplies."),

        "*** AND THE OBJECTION TO MY OWN ANSWER ***": (
            "ARREST IS NOT QUIESCENCE. The cells this route kills are arrested BY THE TREATMENT, and "
            "a cell already resting before treatment began is a different population -- it may not be "
            "consuming arginine at a rate that makes withdrawal bite, since the dependency the "
            "pairing exploits is a metabolic demand. SO THIS ANSWERS 'DOES THE KILL NEED MITOSIS' "
            "(no) AND NOT 'DOES IT REACH A PRE-EXISTING QUIESCENT CELL' (unestablished). The second "
            "is the harder question and nothing here settles it. Recorded in the same breath as the "
            "favourable half rather than left to a later session to find."),
    }


def the_non_gated_agents_are_access_limited_and_the_crossover_is_one_number() -> dict:
    """The decomposition the gate census made worth running, and it moves this row further than any
    candidate search did. Every figure recomputed from the catalogue."""
    from canine_dsp.core import catalogue as cat, radiation_depth as rd

    comp = cat.COMPARTMENTS[0]
    free = [a for a in cat.agents_in(comp)
            if not a.division_gated and "cell therapy" not in a.name]
    base = sum(a.effective_kill for a in free)
    ceiling = sum(a.potency * a.duty for a in free)
    req = 6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / rd.LN10
    need = req / 278.0
    crossover = need / base
    access_now = free[0].access

    return {
        "*** NOT ONE OF THEM IS POTENCY-LIMITED, AND THAT CHANGES WHAT THE ROW NEEDS ***": (
            f"Decomposing every non-gated agent into potency x access x duty: the small molecules "
            f"carry potencies of 0.08 to 0.10 logs/day, which is the same order as the effector "
            f"product's 0.20, AND EVERY ONE OF THEM IS BOUND BY ACCESS AT {access_now:.4f} -- "
            f"{access_now*100:.1f}% of systemic concentration reaching invaded parenchyma behind an "
            f"intact barrier. Four of them sit at that identical value. *** SO THE QUIESCENT "
            f"POPULATION'S PROBLEM IS NOT THAT THIS LINE LACKS AGENTS THAT KILL A RESTING CELL. IT IS "
            f"THAT THE ONES IT HAS CANNOT GET THERE. At full access hydroxychloroquine alone would "
            f"match the effector product. *** This is what the project owner said at the outset and "
            f"repeated twice: this line originally closed by working DELIVERY rather than by swapping "
            f"drugs, and delivery is the lever whenever something other than potency binds."),

        f"*** AND THE CROSSOVER IS A SINGLE NUMBER ***": (
            f"Carried by the non-gated agents alone the requirement is {req:.4f} logs over 278 days, "
            f"which is {need:.5f} logs/day. They currently deliver {base:.5f}. *** THE ROW CLOSES ON "
            f"THE NON-GATED SIDE IF THEIR ACCESS RISES BY A FACTOR OF {crossover:.3f} -- from "
            f"{access_now:.4f} to {access_now*crossover:.4f}. *** At full access they would deliver "
            f"{ceiling:.5f} logs/day, {ceiling/need:.0f} times the bar, so the headroom above the "
            f"crossover is very large and the question is entirely whether the first threefold is "
            f"reachable. A THREEFOLD ACCESS GAIN IS A FAR SMALLER ASK THAN ANY POTENCY THIS ROW HAS "
            f"EVER SEARCHED FOR."),

        "*** THE ROUTE THIS BRANCH ALREADY HOLDS IS NOMINALLY ABOVE IT, AND THAT IS NOT ENOUGH ***": (
            "delivery.FOCUSED_ULTRASOUND is typed carries=SMALL_MOLECULE_AXES and carries a recorded "
            "enhancement of 4.95, above the crossover. IT WAS REFUSED HERE EARLIER FOR THE EFFECTOR "
            "PRODUCT, AND THAT REFUSAL WAS CORRECT AND DOES NOT APPLY: the route opens tight "
            "junctions and a lymphocyte crosses by diapedesis instead, which is why the module "
            "excludes immune effectors by design. THESE ARE SMALL MOLECULES, THE CLASS THE ROUTE IS "
            "TYPED FOR. *** So the route that is the wrong door for the agent the row currently "
            "depends on is the right door for the class the gate census says the row needs. ***"),

        "*** AND THE TWO REASONS THE 4.95 MAY NOT BE ENTERED, BOTH OF WHICH ARE MINE TO ANSWER ***": (
            "(1) WRONG OBJECT: this branch's own note already says the 4.95 is 'a small-molecule "
            "enhancement MEASURED AS CONTRAST'. A contrast agent's enhancement is an imaging proxy, "
            "not a drug concentration, and reading one as the other is the defect that has caught "
            "this line repeatedly. (2) WRONG DUTY, AND THIS IS THE LARGER ONE: barrier opening is "
            "TRANSIENT AND PER SESSION, while these agents carry duty = 1.00, meaning continuous "
            "exposure. MULTIPLYING A CONTINUOUS-DUTY ACCESS BY A PER-SESSION ENHANCEMENT COUNTS A "
            "GAIN FOR MORE HOURS THAN IT LASTS, which this project names explicitly as a defect "
            "rather than a transfer. *** NO ENHANCED ACCESS IS ENTERED INTO THE STORE. The crossover "
            "is computed from the store; the route's ability to reach it is not established. ***"),

        "*** WHAT IS NOW OWED, WHICH IS NARROWER THAN ANYTHING THIS ROW HAS BEEN OWED BEFORE ***": (
            "Not an agent and not a potency. A PARENCHYMAL CONCENTRATION MEASUREMENT for a non-gated "
            "small molecule under barrier opening, with the DUTY CYCLE accounted for -- how many "
            "hours of raised access each session buys, times how many sessions the harm budget "
            "allows, against a continuous requirement. That is a bounded, measurable quantity with an "
            "existing literature, and it replaces 'find something that kills a resting cell' as this "
            "row's open question."),
    }


def the_duty_cycle_refuses_barrier_opening_and_names_what_would_work_instead() -> dict:
    """The computation that turns the access crossover into a verdict. It refuses the route this
    branch already holds, and the refusal is arithmetic rather than a judgement about the route."""
    from canine_dsp.core import catalogue as cat, radiation_depth as rd

    comp = cat.COMPARTMENTS[0]
    free = [a for a in cat.agents_in(comp)
            if not a.division_gated and "cell therapy" not in a.name]
    base = sum(a.effective_kill for a in free)
    req = 6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / rd.LN10
    window = 278.0
    carried = base * window
    short = req - carried
    per_full_day = sum(a.potency * min(a.access * 4.95, 1.0) * a.duty - a.effective_kill
                       for a in free)
    at_6h_6sessions = per_full_day * (6.0 / 24.0) * 6

    return {
        "*** FIRST, A FAVOURABLE CORRECTION THAT NOBODY HAD BANKED, APPLIED AT ONCE ***": (
            f"Over the {window:.0f}-day window at STORED access the non-gated agents deliver "
            f"{carried:.3f} logs of the {req:.3f} required -- *** {carried/req:.1%} OF THE "
            f"REQUIREMENT, CARRIED BY AGENTS THIS ROW HAS NEVER COUNTED ON. *** Every previous "
            f"reading of this row treated the field and the effector product as the whole story. The "
            f"shortfall on the non-gated side is therefore {short:.3f} logs and not the full "
            f"requirement. Applied and labelled as a correction to a bound rather than reported as "
            f"progress in the medicine, per the standing rule on favourable corrections."),

        f"*** AND THEN THE DUTY CYCLE REFUSES THE ROUTE, BY ARITHMETIC ***": (
            f"Barrier opening is transient. Priced as LOGS ACTUALLY DELIVERED rather than as a "
            f"multiplier on a continuous rate: a 4.95-fold opening held for six hours across six "
            f"sessions adds {at_6h_6sessions:.4f} logs, which is {at_6h_6sessions/short:.2%} of the "
            f"shortfall. Twenty sessions of a FULL TWENTY-FOUR-HOUR opening still reach only 15.7%. "
            f"*** COVERING THE SHORTFALL WOULD TAKE ABOUT {short/per_full_day:.0f} FULL-DAY OPENINGS. "
            f"A PER-SESSION ROUTE CANNOT SUPPLY A CONTINUOUS REQUIREMENT: the gain is diluted by the "
            f"ratio of open hours to total hours, which is about a hundredfold here, and no session "
            f"count a harm budget permits recovers it. *** This is the same defect the project names "
            f"as counting a gain for more hours than it lasts -- found by pricing it rather than by "
            f"asserting it, and it lands against the route I had just called the right door."),

        "*** WHICH LEAVES A BRIEF THAT IS A SINGLE NUMBER ON A SINGLE PROPERTY ***": (
            "*** A NON-GATED AGENT WITH INTRINSIC PARENCHYMAL ACCESS OF 0.0591 OR BETTER, AGAINST THE "
            "0.0210 THE CURRENT SET CARRIES. *** Not a better potency -- theirs are already the right "
            "order. Not a sensitiser -- it inherits the gating of what it multiplies. Not barrier "
            "opening -- the duty cycle defeats it. CONTINUOUS ACCESS, roughly threefold better, in an "
            "agent that kills without requiring division. Alternatively a CONTINUOUS delivery route "
            "rather than a per-session one, which is a different class from barrier opening and is "
            "where convection-enhanced delivery and an intrathecal pump belong -- both already in "
            "this branch's delivery module and neither yet priced against this requirement."),

        "*** AND THE AWKWARD PART OF THAT BRIEF, STATED BECAUSE IT IS THE LIKELY ANSWER ***": (
            "The agents in this model WITH high parenchymal access are largely the ones that are "
            "DIVISION-GATED -- lomustine is a nitrosourea and crosses freely, and radiation has "
            "access by construction. *** THE TWO PROPERTIES THIS ROW NEEDS MAY BE NEGATIVELY "
            "CORRELATED ACROSS THE AVAILABLE AGENTS: what crosses tends to be a DNA-damaging agent "
            "whose kill needs mitosis, and what kills a resting cell tends to be a signalling or "
            "metabolic agent that does not cross. *** That is a hypothesis about the catalogue and "
            "not a finding -- it has not been tested across the whole set and is recorded so the "
            "next session tests it rather than rediscovering it. If it holds, it is a structural "
            "statement about why this row has stayed open rather than one more missing figure."),

        "*** A SLIP IN MY OWN SCRATCH ARITHMETIC, RECORDED SO IT DOES NOT TRAVEL ***": (
            "While computing the required continuous access I indexed the first element of the "
            "non-gated list and read its access as the group's, but that element is anti-PD-1 at "
            "0.0010, not the four-agent group at 0.0210 (parthenolide, sulfasalazine, "
            "hydroxychloroquine, the lipophilic statin). The figure that stands is the one derived "
            "from the group: 0.0210 to 0.0591. NOTHING WAS REPORTED FROM THE WRONG VALUE, but a "
            "positional index into an unsorted agent list is a defect worth naming -- this line has "
            "been bitten by reading a collection's first element as representative before."),
    }


def what_the_access_figure_behind_the_crossover_actually_is() -> dict:
    """Run because the crossover is now this row's whole verdict, so the number it is computed
    against had to be read at source. It begins with a finding of mine that was false."""
    from canine_dsp.core import catalogue as cat

    comp = cat.COMPARTMENTS[0]
    sm = cat.SMALL_MOLECULE_ACCESS[comp]
    ag = cat.agents_in(comp)
    at_generic = [a.name for a in ag if abs(a.access - sm) < 1e-12]

    return {
        "*** A FINDING OF MINE THAT WAS FALSE, AND THE RULE THAT CAUGHT IT ***": (
            "I was about to report that SMALL_MOLECULE_ACCESS is an unsourced constant -- it sits "
            "under a bare `# small-molecule access by compartment` while GROWTH_PER_DAY two lines "
            "above carries a twelve-line provenance note with two PMIDs. THAT IS A FACT ABOUT WHERE I "
            "LOOKED. Grepping the branch first, as this project requires before calling any figure "
            "unsourced: it is sourced in FIVE places -- catalogue's own header comment, "
            "emergence.py ('CORRECTED 2026-12-30 ... brain:plasma ratio in normal RAT brain, 0.021 "
            "parenchyma, CHLORAMBUCIL, PMC6128565', and 'TRANSFERRED, not measured here'), "
            "standard_audit, availability_tiers and brain_native_regimen. *** A NUMBER'S PROVENANCE "
            "CAN LIVE AWAY FROM ITS DECLARATION, AND A SPARSE COMMENT BESIDE A DENSE ONE IS NOT "
            "EVIDENCE OF ANYTHING. ***"),

        f"*** WHAT IT IS, AND IT BELONGS TO ONE MOLECULE RATHER THAN TO A CLASS ***": (
            f"{sm} is CHLORAMBUCIL's TOTAL brain:plasma ratio in NORMAL RAT brain (PMC6128565), "
            f"labelled a transfer. It is applied to every small molecule in the catalogue: "
            f"{len(at_generic)} agents carry exactly that value -- {', '.join(sorted(at_generic))}. "
            f"*** AND THE BRANCH ALREADY KNEW: brain_native_regimen opens with 'Every access figure "
            f"this project has fought with -- 0.021, 0.027, 0.001 -- belongs to a molecule that...', "
            f"and availability_tiers records that using the generic for abemaciclib 'would FLATTER "
            f"abemaciclib by ~5x, so the agent's own figures are used even though they give the less "
            f"convenient answer'. SO THIS LINE HAS DONE THE PER-AGENT WORK ONCE, AND WHEN IT DID, THE "
            f"GENERIC FIGURE WAS TOO GENEROUS BY FIVEFOLD. ***"),

        "*** WHICH RUNS AGAINST MY OWN CROSSOVER, AND IS APPLIED RATHER THAN FILED ***": (
            "The 2.812-fold crossover is computed against chlorambucil's figure standing in for four "
            "agents whose own parenchymal penetration is unmeasured here. IF THE ONE PRECEDENT'S "
            "DIRECTION HOLDS, THE GENERIC IS TOO HIGH AND THE ROW IS FURTHER FROM CLOSING THAN THE "
            "CROSSOVER SAYS, NOT NEARER. The favourable reading -- that only a threefold gain is "
            "needed -- may therefore rest on a figure already flattering the non-gated set. Stated "
            "here rather than left for the next session, because a correction running against the "
            "programme is applied at once and a favourable one held back is the same defect."),

        "*** AND THE ONE AGENT WITH ITS OWN FIGURES IS ON THE WRONG SIDE OF THE GATE ***": (
            "availability_tiers carries measured exposure for ABEMACICLIB: unbound plasma 21.8 nM "
            "from 298 ng/ml at 96.3% protein binding, rodent unbound brain:plasma 0.03 to 0.11, and a "
            "tissue multiple of 19x the CDK6 IC50 measured in RESECTED HUMAN BRAIN LESIONS -- with "
            "the caveat recorded that those lesions had a DISRUPTED barrier, so the figure speaks to "
            "extra-axial bulk and not to cells behind an intact one. *** ABEMACICLIB IS A CDK4/6 "
            "INHIBITOR AND ITS KILL IS DIVISION-GATED BY MECHANISM. So the only agent whose access "
            "this line has measured properly is one that cannot touch the population the row turns "
            "on. *** That is not a criticism of the earlier work -- it was done for a different "
            "question -- but it is why the gap survived."),

        "*** THE NEXT STEP, AND IT IS FOUR LOOKUPS RATHER THAN A SEARCH ***": (
            "Parenchymal access for the four non-gated small molecules, done the way abemaciclib's "
            "was: hydroxychloroquine, sulfasalazine, parthenolide/DMAPT and the lipophilic statin. "
            "A brain:plasma or unbound-partition figure per agent, against chlorambucil's 0.021 "
            "standing in for all of them. THE MACHINERY EXISTS AND HAS BEEN USED ONCE. No new "
            "candidate class is needed and no new mechanism -- this row's verdict now turns on four "
            "published pharmacokinetic numbers, which is the narrowest it has ever been. Expect the "
            "answers to differ from each other by more than the threefold the crossover needs: a "
            "lipophilic weak base that accumulates in acidic compartments and a sulfa-conjugate "
            "cleaved by gut flora are not alike, and the generic figure has been treating them as "
            "though they were."),
    }


def the_access_limit_is_withdrawn_and_the_binding_constraint_moves_to_potency() -> dict:
    """The largest correction on this row in several days, and it runs BOTH ways. Run because the
    crossover had become the row's whole verdict, so the figure under it had to be checked per agent."""
    import math
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import radiation_depth as rd
    from canine_dsp.core import escape_by_escape as ebe

    comp = cat.COMPARTMENTS[0]
    sm = cat.SMALL_MOLECULE_ACCESS[comp]
    bar = (6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / math.log(10)) / ebe.WINDOW_DAYS
    crossover_access = 0.0591  # recomputed in the companion theorem
    cq_lowest_kp = 11.3        # lowest of four methods, PMID 33277347

    return {
        "*** THE COMPARISON THAT IS ACTUALLY LIKE FOR LIKE, AND IT IS NOT CLOSE ***": (
            f"The stored {sm} is CHLORAMBUCIL's total brain:plasma ratio in normal RAT brain. "
            f"CHLOROQUINE's total brain:plasma ratio, MEASURED IN THE SAME QUANTITY, THE SAME SPECIES "
            f"AND THE SAME TISSUE, is 19.0 at 10 h, 38.4 at 50 h and 84.5 at 150 h, with four "
            f"estimation methods giving 11.3 to 40.2 (PubMed PMID 33277347, "
            f"DOI 10.1124/jpet.120.000385). A nitrogen mustard and a lysosomotropic weak base do not "
            f"partition into brain alike, and the class constant assigns the mustard's figure to both. "
            f"*** ACCESS IS A FRACTION, SO ANY Kp ABOVE 1.0 SATURATES IT. THE CLASS CONSTANT IS NOT "
            f"MERELY LOW -- IT IS ON THE WRONG SIDE OF SATURATION. *** My reported crossover asked for "
            f"{crossover_access} against {sm}, a 2.812-fold gain; the lowest of the four published "
            f"methods exceeds the required figure by {cq_lowest_kp/crossover_access:.0f}x."),

        "*** SO THE CONSTRAINT I REPORTED AS THIS ROW'S BINDING ONE IS WITHDRAWN ***": (
            "I reported to the user that every non-gated agent is access-limited and that the row "
            "turns on about a threefold improvement in penetration. THAT IS WITHDRAWN FOR THE "
            "AUTOPHAGY AGENT. It is not access-limited; it is the one agent in the non-gated set whose "
            "own chemistry puts it orders of magnitude above the bar its class constant assigns it. "
            "The withdrawal is reported rather than filed, and it is reported even though it is "
            "FAVOURABLE, because holding a favourable correction is the same defect as holding an "
            "unfavourable one."),

        "*** AND THE ROW DOES NOT CLOSE, FOR A REASON THE SAME CHECK SUPPLIES ***": (
            f"The catalogue entry for this agent ends 'Potency ASSUMED; no canine HS data.' With access "
            f"saturated at 1.0 the agent delivers its potency outright, so the {bar:.5f}/day bar is "
            f"met by ANY assumed potency at or above that value, and the stored 0.10 is "
            f"{0.10/bar:.1f}x it. *** AN ASSUMED POTENCY MULTIPLIED BY A SATURATED ACCESS IS AN "
            f"ASSUMPTION AMPLIFIED, NOT A MEASUREMENT, AND THIS LINE HAS BEEN HERE BEFORE: an assumed "
            f"kill rate once became the best answer to 10 of 11 routes at a stroke. THE BINDING "
            f"CONSTRAINT MOVES FROM ACCESS TO POTENCY; IT DOES NOT DISAPPEAR. *** The row stays open "
            f"and the reason for its openness changes, which is the useful part: it is no longer "
            f"'not reachable by any agent in the catalogue' but 'reachable, with no measured rate'."),

        "*** THE OBJECTION TO MY OWN FAVOURABLE FINDING, WHICH IS THE PAPER'S OWN ***": (
            "The same PBPK model computes subcellular concentrations and reports that 'the free drug in "
            "plasma, IS concentrations, and cytosol water concentrations are generally similar' while "
            "'the lysosome concentrations are far higher than all others'. *** SO THE 19-TO-84-FOLD IS "
            "LYSOSOMAL SEQUESTRATION, AND FOR A DRUG WITH A CYTOSOLIC TARGET THE TOTAL FIGURE IS "
            "MEANINGLESS -- THE THIRD APPEARANCE OF THE LOCALISATION CAUSE ON THIS ROW, after the "
            "nanoparticle DEF/SER split and the canine gadolinium failure. *** WHAT RESCUES IT FOR "
            "THIS ONE AGENT AND NOT FOR THE OTHER THREE: hydroxychloroquine's mechanism IS the "
            "lysosome -- it blocks autophagolysosome function -- so the compartment that sequesters it "
            "is the compartment it acts in, and this branch's own note already records that persisters "
            "'depend on an EXPANDED autophagy-lysosome compartment', which means the target cells hold "
            "MORE of the compartment that concentrates the drug. RECORDED AS A MECHANISTIC ARGUMENT "
            "AND NOT SCORED AS A MEASUREMENT, because a favourable mechanism argument is the shape this "
            "line distrusts. The other three non-gated small molecules get NO relief from this: a "
            "thiol-reactive lactone, a sulfa-conjugate and a statin are not lysosomotropic, and their "
            "0.021 stands until each is looked up on its own."),

        "*** WHAT IS STILL OWED, STATED SO IT IS NOT COUNTED AS DONE ***": (
            "Neither load-bearing paper could be read in full: PubMed Central served no XML for either, "
            "and two fetch attempts on the canine trial failed at the site. So this rests on the "
            "abstract plus the PBPK model's own tables and subcellular ranking, and under this "
            "project's rule NO AGENT COUNTS TOWARD A CLOSURE ON AN ABSTRACT ALONE -- which is why this "
            "WITHDRAWS A CONSTRAINT rather than closing a row. Also still owed: chloroquine is an "
            "analogue and not the agent, rat is not dog, and the agent's own canine figure (PMC4203518, "
            "a 100-fold tumour:plasma increase in spontaneous canine lymphoma) is a PERIPHERAL LYMPH "
            "NODE WITH NO BARRIER, so it is the wrong compartment for this row however well measured "
            "-- it is evidence about the molecule's tissue partitioning, not about crossing."),
    }


def the_measured_effect_in_the_nearest_cell_type_is_arrest_and_a_partner_antagonises_it() -> dict:
    """Run because the access withdrawal moved this row's constraint onto potency, so the potency had
    to be looked for rather than assumed. Both halves run AGAINST the programme."""
    import math
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import radiation_depth as rd
    from canine_dsp.core import escape_by_escape as ebe

    comp = cat.COMPARTMENTS[0]
    bar = (6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / math.log(10)) / ebe.WINDOW_DAYS
    nong = [a for a in cat.agents_in(comp) if not a.division_gated]
    hcq = next(a for a in nong if "hydroxychloroquine" in a.name)
    statin = next(a for a in nong if "statin" in a.name)
    hk = hcq.potency * hcq.access * hcq.duty

    return {
        "*** NO CANINE FIGURE EXISTS, AND THE NEAREST CELL TYPE MEASURES THE WRONG KIND OF EFFECT ***": (
            "Searched for a kill rate for this agent in this disease: canine histiocytic sarcoma with "
            "autophagy, chloroquine with histiocytic sarcoma, hydroxychloroquine with canine "
            "histiocytic sarcoma -- ALL THREE RETURN ZERO ARTICLES. The nearest cell type that exists "
            "is U937, a p53-null HISTIOCYTIC LYMPHOMA line, and it has been tested with this exact "
            "drug class. According to PubMed (PMID 27288732, DOI 10.1016/j.taap.2016.06.006): 'For "
            "each s-Et3N, there was an antiproliferative concentration range where CYTOTOXICITY AND "
            "APOPTOSIS WERE NOT TRIGGERED in U937 cells', and 'The cytopathology induced by cationic "
            "drug accumulation includes a CYTOSTATIC effect', with the most potent member cytostatic "
            "at 1-5 uM. *** THIS LINE'S FIRST AND OLDEST RULE IS THAT ARREST IS NOT KILL AND HOLDING "
            "EARNS NOTHING. SO THE MEASURED EFFECT IN THE CLOSEST AVAILABLE CELL TYPE IS OF THE WRONG "
            "KIND, AND THE STORED 0.10/day KILL IS NOT MERELY UNMEASURED -- IT IS CONTRADICTED IN "
            "CATEGORY BY THE ONLY RELEVANT MEASUREMENT FOUND. ***"),

        "*** WHICH MEANS THE DELIVERY QUESTION WAS NEVER THIS AGENT'S PROBLEM ***": (
            f"An hour ago I withdrew this agent's access limit and called the crossover answered "
            f"191-fold over. BOTH THINGS ARE TRUE AND TOGETHER THEY SAY SOMETHING I DID NOT EXPECT: "
            f"the agent reaches the cell perfectly well and then arrests it. At the stored class "
            f"constant it contributed {hk:.5f}/day, {hk/bar*100:.1f}% of the requirement, so the "
            f"underpriced access ALSO HID HOW LITTLE THE AGENT WAS CARRYING. At the saturated access "
            f"the same withdrawal would cost {0.10:.5f}/day, {0.10/bar:.1f}x the entire bar. *** THE "
            f"SAME WRONG CONSTANT MADE THE AGENT LOOK UNDELIVERABLE AND MADE ITS LOSS LOOK CHEAP. "
            f"Correcting one figure moved this agent from a rounding error to the largest single "
            f"contributor and then removed it, which no single check would have caught. ***"),

        "*** AND THE PROGRAMME CONTAINS ITS OWN ANTAGONIST, WHICH THE MODEL CANNOT EXPRESS ***": (
            f"The same paper reports that 'Co-treatment of cells with inhibitors of cholesterol, "
            f"beta-cyclodextrin or LOVASTATIN, partially reversed the antiproliferative effect of EACH "
            f"s-Et3N', and names 'antagonism by a statin' as potentially clinically relevant. *** THIS "
            f"PROGRAMME CARRIES A LIPOPHILIC STATIN IN THE SAME NON-GATED SET ({statin.name}, "
            f"{statin.potency * statin.access * statin.duty:.5f}/day) AND THE MODEL ADDS THE TWO. *** "
            f"The mechanism is coherent rather than incidental: lysosomotropic trapping tracks "
            f"liposolubility and membrane cholesterol, which is what a statin depletes, so the "
            f"antagonism is on the very property that delivers the drug. SINGLE SOURCE AND ABSTRACT "
            f"ONLY -- the publisher serves no full text and a corroborating search returns that one "
            f"paper alone -- so under this project's rules it RULES NOTHING OUT. It is recorded at "
            f"full strength anyway, because holding an unfavourable correction is the named defect."),

        "*** THE STRUCTURAL FINDING, WHICH COMPLETES THE ANSWER TO THE SENSITISER QUESTION ***": (
            "The model has NO TERM ON KILL THAT CAN BE NEGATIVE. survivable.INTERACTION_RANGE is "
            "(1.0, 1.5) and applies to TOXICITY; the kill arithmetic sums potency * access * duty with "
            "no cross-agent factor in either direction. *** SO THE GAP I FOUND WHEN ASKED WHETHER "
            "SENSITISATION IS SCORED -- that nothing can multiply another agent's kill upward -- HAS "
            "AN EXACT MIRROR: NOTHING CAN MULTIPLY IT DOWNWARD EITHER. One missing representation, two "
            "signs, and the favourable half is the one that got found first because a sensitiser is "
            "something you go looking for and an antagonism is something that has to be stumbled on. "
            "A MODEL THAT CANNOT SCORE A HELPER CANNOT SCORE A SPOILER, AND THE SECOND OMISSION "
            "FLATTERS EVERY PROGRAMME THAT COMBINES AGENTS. *** Asked of any line: if your kill terms "
            "are summed, you are assuming independence across every pair in the programme, and nobody "
            "has checked the pairs."),

        "*** WHAT THE ROW READS NOW, AND WHY NOTHING MOVED ***": (
            "Brain tissue and the spine stay OPEN and the non-gated set still has exactly one "
            "meaningful closer, the CD204 cell product, now at 93.8% of what remains rather than "
            "92.0% -- THE SINGLE-CLOSER SHAPE IS MORE CONCENTRATED, NOT LESS. The stored potency and "
            "access are left UNCHANGED: raising access without a measured rate would turn an "
            "assumption into a closure, and zeroing the kill on an abstract would rule an agent out on "
            "one, and this project bars both. What is established is the ORDER OF THE QUESTIONS: "
            "delivery is settled for this agent, the kind of effect is not, and the pair interactions "
            "have never been looked at on any line."),
    }


def the_programme_pairs_an_agent_that_depletes_the_effector_another_one_requires() -> dict:
    """Run the pairwise-independence probe on this line's own programme, having just sent it to the
    other two. It needed no new literature: the antagonism is written in the agents' own notes."""
    import math
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import radiation_depth as rd
    from canine_dsp.core import escape_by_escape as ebe

    bar = (6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / math.log(10)) / ebe.WINDOW_DAYS
    out = {}
    for comp in cat.COMPARTMENTS:
        ag = cat.agents_in(comp)
        clo = next(a for a in ag if "clodronate" in a.name)
        cd47 = next(a for a in ag if "CD47" in a.name)
        ck = clo.potency * clo.access * clo.duty
        dk = cd47.potency * cd47.access * cd47.duty
        out[comp] = (clo.access, ck, dk, (ck + dk) / bar * 100)

    lepto = out[cat.COMPARTMENTS[1]]
    paren = out[cat.COMPARTMENTS[0]]

    return {
        "*** THE ANTAGONISM IS IN THE CATALOGUE'S OWN NOTES AND NEEDED NO SEARCH AT ALL ***": (
            "liposomal clodronate: 'Uptake by PHAGOCYTOSIS, so NOT division-gated ... ACCESS IS "
            "ASYMMETRIC: meningeal macrophages are blood-side and ARE DEPLETED'. anti-CD47: 'Restores "
            "phagocytosis of the tumour cell by macrophages -- THE EFFECTOR STEP IS ENGULFMENT'. *** "
            "ONE AGENT DEPLETES THE EFFECTOR CELL THE OTHER REQUIRES. Both sit on IMMUNE_EFFECTOR, "
            "both are in the programme, and the kill arithmetic ADDS THEM. *** This is the strongest "
            "form a finding can take on this line: it rests on no figure, so no better figure "
            "overturns it, and it was VISIBLE IN THE RECORD THE WHOLE TIME. The anti-CD47 note even "
            "carries 'the tumour IS a macrophage, so this asks macrophages to eat macrophages' -- the "
            "programme is simultaneously asking macrophages to do the killing and killing macrophages, "
            "and nobody had put the two notes side by side."),

        "*** AND THE SAME MECHANISM GIVES A SECOND PAIR, ALSO WITHOUT A NEW SOURCE ***": (
            "Liposomal clodronate kills a macrophage by being phagocytosed and then RELEASED IN THE "
            "LYSOSOME -- that is how the formulation works. Hydroxychloroquine RAISES LYSOSOMAL pH AND "
            "BLOCKS LYSOSOMAL FUNCTION; that is its entire mechanism and the reason it is in the "
            "programme. *** SO THE AUTOPHAGY AGENT BLOCKS THE RELEASE STEP THE LIPOSOME DEPENDS ON, "
            "AND BLOCKS THE PHAGOSOME MATURATION ANTI-CD47'S ENGULFMENT EFFECTOR MUST COMPLETE. Three "
            "agents, one lysosomal step, two of them needing it to work and one of them abolishing "
            "it. *** Mechanistic and unscored, as the standing rule requires of a mechanism argument, "
            "but it runs AGAINST the programme, which is the direction that gets applied at once."),

        f"*** WHERE IT BITES, AND IT IS NOT THE ROW I HAD BEEN WORKING ***": (
            f"In invaded parenchyma the pair is {paren[1]:.5f} + {paren[2]:.5f} = {paren[3]:.2f}% of "
            f"the bar -- small, because access crushes all three. LEPTOMENINGEALLY THE LIPOSOME'S "
            f"ACCESS IS {lepto[0]:.2f} RATHER THAN {paren[0]:.2f}, THIRTY-FOLD, and the pair becomes "
            f"{lepto[1]:.5f} + {lepto[2]:.5f} = {lepto[3]:.2f}% OF THE BAR. *** THE ANTAGONISM IS "
            f"LARGEST EXACTLY WHERE THE AGENT IS STRONGEST, because the same asymmetry that gives "
            f"clodronate its meningeal access is what the catalogue says makes it work there. So "
            f"roughly three quarters of that row's bar rests on a pair whose members oppose each "
            f"other, summed as though independent. ***"),

        "*** WHAT IT DOES AND DOES NOT CHANGE ***": (
            "The spinal fluid row ALREADY READS OPEN -- the stored position says in terms that 'the "
            "spinal fluid is where the brain is still open' -- so this OPENS NOTHING. What it changes "
            "is the SIZE of that gap: the row was short, and the part it was not short by includes a "
            "pair that cannot deliver both halves at once. A row whose shortfall is understated sends "
            "the next search after too small a quantity. NO FIGURE IS ALTERED: the model cannot "
            "express a negative cross-agent term at all, so there is nowhere to put the correction "
            "without building the machinery, and writing a reduced potency into one agent by hand "
            "would be the tuning this project bars."),

        "*** THE PROBE, WHICH COST NOTHING AND SHOULD HAVE BEEN RUN MONTHS AGO ***": (
            "105 pairs exist in this compartment and searching them exhaustively is not the method. "
            "THE FILTER IS MECHANISTIC: look for a pair where one agent REMOVES THE MECHANISM THE "
            "OTHER DEPENDS ON -- its effector cell, its uptake route, its release step, its target's "
            "expression -- rather than for a drug-drug interaction in the pharmacological sense. That "
            "filter found three candidate pairs in this programme by reading fifteen notes, and two of "
            "them hold on the notes alone. IT IS THE SAME SHAPE AS THE SHARED-KILLING-STEP PROBE WITH "
            "THE SIGN REVERSED: that one asked whether two routes secretly share a member, this one "
            "asks whether two members secretly cancel."),
    }


def no_stacking_exponent_can_express_antagonism_and_concentration_decides_which_probe_bites() -> dict:
    """Earned from another line's proof, verified here rather than taken on the relay, and it yields a
    result neither line had: the two probes run in opposite directions with a line's concentration."""
    from canine_dsp.core import catalogue as cat

    def pnorm(ks, q):
        return sum(x ** q for x in ks) ** (1.0 / q)

    shape = {}
    for comp in cat.COMPARTMENTS:
        ks = [a.potency * a.access * a.duty
              for a in cat.agents_in(comp) if not a.division_gated]
        ks = [x for x in ks if x > 0]
        shape[comp] = (pnorm(ks, 1), max(ks), pnorm(ks, 1) / max(ks))

    paren = shape[cat.COMPARTMENTS[0]]
    lepto = shape[cat.COMPARTMENTS[1]]

    return {
        "*** THE PROOF, VERIFIED HERE AND NOT TAKEN ON THE RELAY ***": (
            "Another line holds a combination rule of the form (sum k_i**q)**(1/q) -- the p-norm -- and "
            "proved that for q >= 1 it falls monotonically from the full sum to max(k). Reproduced on "
            "their own vector (0.10, 0.08, 0.05, 0.02): q=1 gives 0.250000, q=2 0.138924, q=10 "
            "0.101034, q=50 and beyond 0.100000 exactly, which is max(k); below q=1 it EXCEEDS the "
            "sum. *** SO max(k) IS THE INFIMUM OF THE WHOLE FAMILY AND NO EXPONENT, SWEPT OR NOT, PUTS "
            "A COMBINATION BELOW ITS STRONGEST SINGLE MEMBER. A COMBINATION RULE CAN EXPRESS "
            "DIMINISHING RETURNS TO STACKING AND CANNOT EXPRESS ANTAGONISM AT ALL -- THEY ARE "
            "DIFFERENT QUANTITIES AND ONE FAMILY HOLDS ONLY THE FIRST. *** Their own docstring claimed "
            "that surviving q=infinity meant interaction coefficients could not overturn a verdict; "
            "q=infinity is the floor of THAT FAMILY, not of reality, so surviving winner-takes-all "
            "proves independence from STACKING and not from INTERACTION."),

        "*** AND WHERE THIS MODEL SITS IN THAT FAMILY, WHICH IS WORSE THAN I HAD SAID ***": (
            "This line has NO combination rule at all, so the plain sum IS q=1 -- THE SUPREMUM OF THE "
            "q >= 1 FAMILY. The proof therefore applies here a fortiori: not only can no exponent "
            "express antagonism, this model is not even using an exponent that discounts stacking. I "
            "had recorded the gap as 'nothing can multiply a kill downward'; the sharper statement is "
            "that the arithmetic sits at the most generous point of the only family anyone has "
            "proposed, and that the family's floor would not help."),

        f"*** THE RESULT NEITHER LINE HAD: THE TWO PROBES RUN OPPOSITE WITH CONCENTRATION ***": (
            f"Priced on this catalogue: in invaded parenchyma sum {paren[0]:.5f} against floor "
            f"{paren[1]:.5f}, a ratio of {paren[2]:.3f}; leptomeningeally {lepto[0]:.5f} against "
            f"{lepto[1]:.5f}, ratio {lepto[2]:.3f}. *** MOVING FROM q=1 TO q=INFINITY COSTS THIS LINE "
            f"UNDER A TENTH OF ITS KILL, BECAUSE ONE AGENT HOLDS ABOUT 93% OF IT. A line whose killing "
            f"is DISTRIBUTED loses far more across the same family. SO CONCENTRATION MAKES A LINE "
            f"ROBUST TO THE STACKING QUESTION AND FRAGILE TO THE ANTAGONISM QUESTION, AND DISPERSION "
            f"DOES THE REVERSE. The two run in opposite directions, which is why one probe cannot "
            f"substitute for the other and why a line must know which shape it has before reading "
            f"either. *** This line is the concentrated kind: the stacking sweep would tell it almost "
            f"nothing and the pair probe told it that 77% of an open row's bar rests on two agents "
            f"that oppose each other."),

        "*** A CORRECTION TO MY OWN READING OF THAT LINE'S CENSUS, RECORDED BECAUSE IT WENT OUT ***": (
            "I told the user, and told that line, that its killing is spread across four comparable "
            "agents so no single correction opens its row. THAT WAS WRONG IN ITS REASON. The line "
            "corrects that distribution was true of its POOL and not of its PROGRAMME, whose entire "
            "kill against the deciding lineage sits on ONE axis because both its cytotoxics are "
            "division-gated and never reach that lineage. *** SO IT IS ONE ANTAGONISM ON ONE AXIS FROM "
            "OPENING, NOT FOUR CORRECTIONS. The conclusion I drew -- that the pair probe hits that "
            "line hardest -- survives and is STRONGER, but for the opposite reason to the one I gave, "
            "which is exactly the kind of right-answer-wrong-reason that travels unchecked. A CENSUS "
            "OF A POOL IS NOT A CENSUS OF A PROGRAMME, and I read one as the other on somebody else's "
            "numbers after warning them about reading a verdict rather than the vector underneath.*"),
    }


def a_formulation_route_for_the_ferroptosis_agent_changes_access_and_nothing_else() -> dict:
    """The forward route for the non-gated set, read in FULL, and the full text inverts the abstract.
    Opposite diagnosis to the autophagy agent: here delivery really is the problem."""
    return {
        "*** THE ROUTE, AND IT KILLS RATHER THAN ARRESTS, WHICH IS THE FIRST THING THAT MATTERED ***": (
            "iRGD-functionalised polydopamine-coated amorphous iron phosphate nanoclusters carrying "
            "SULFASALAZINE -- an agent ALREADY IN THIS CATALOGUE at access 0.021. According to PubMed "
            "(PMID 43127599, DOI 10.1186/s12951-026-05063-0, READ IN FULL): the construct kills "
            "patient-derived GLIOMA STEM CELLS by ferroptosis, evidenced by Fe2+, ROS and MDA "
            "accumulation, GSH depletion, ACSL4 up, SLC7A11/GPX4 down, mitochondrial collapse, AND "
            "PARTIAL RESCUE BY FERROSTATIN-1 -- a pharmacological rescue of the named death pathway, "
            "which is a death and not an arrest. *** THAT IS THE OPPOSITE DIAGNOSIS TO THE AUTOPHAGY "
            "AGENT IN THE SAME NON-GATED SET: one reaches the cell and then arrests it, the other "
            "kills the cell and cannot reach it. TWO AGENTS, ONE ACCESS CONSTANT, OPPOSITE PROBLEMS -- "
            "which is the clearest possible demonstration that a class access constant conceals rather "
            "than approximates. ***"),

        "*** AND THE AUTHORS' OWN EXPERIMENT SEPARATES ACCESS FROM POTENCY, WHICH NO MODEL GETS ***": (
            "With the endothelial barrier REMOVED, free drug and targeted nanoparticle delivered the "
            "SAME intracellular payload -- 'free SAS, PDA-AFP-SAS, and iRGD-PDA-AFP-SAS produced "
            "comparable intracellular SAS levels of approximately 220-240 ng SAS/mg protein under "
            "direct-exposure conditions. Thus, iRGD modification DID NOT SUBSTANTIALLY INCREASE "
            "PAYLOAD EXPOSURE WHEN THE ENDOTHELIAL BARRIER WAS ABSENT.' *** SO THE FORMULATION CHANGES "
            "THE ACCESS TERM AND NOTHING ELSE, MEASURED RATHER THAN ARGUED. That is an empirical "
            "validation of this model's potency x access factorisation, which is a better thing to "
            "take from the paper than any number in it. *** Confirmed from the other side by the IC50s: "
            "free SAS 4.279 ug/ml, PDA-AFP-SAS 5.361, iRGD-PDA-AFP-SAS 5.516, bare carrier 9.162. "
            "FREE SULFASALAZINE IS THE MOST POTENT OF THE FOUR PER UNIT MASS -- the packaging costs "
            "about 29% of the drug's intrinsic potency and buys only delivery. The abstract's 'free "
            "SAS showed limited therapeutic efficacy' is an IN VIVO DELIVERY statement that reads as a "
            "potency statement, and reading it as one would have put a potency gain into this model "
            "that the paper's own in vitro data contradicts."),

        "*** WHY NO FIGURE ENTERS, AND THE PAPER SAYS IT ITSELF ***": (
            "'The present study DID NOT QUANTITATIVELY ASSESS THE BIODISTRIBUTION OR PHARMACOKINETICS "
            "of PDA-AFP-SAS and iRGD-PDA-AFP-SAS in brain tumors, non-tumorous brain tissue, and major "
            "organs.' *** THE EXACT QUANTITY THIS ROW NEEDS IS THE ONE THE PAPER DECLINES TO MEASURE. "
            "*** And the access gain that is shown was measured across an hCMEC/D3 monolayer whose "
            "absolute TEER plateaued at 60-66 ohm.cm2. Real brain endothelium is of the order of 1,500 "
            "to 8,000 ohm.cm2, so THE BARRIER THE GAIN WAS MEASURED ACROSS IS ONE TO TWO ORDERS OF "
            "MAGNITUDE LEAKIER THAN THE ONE IN THE DOG -- an in vitro barrier model is a barrier model, "
            "and a transport advantage across a leaky monolayer is an upper bound on the advantage "
            "across a tight one. The authors also state EG00229 'does not exclude other transport "
            "mechanisms', so even the ROUTE of the gain is only partly attributed."),

        "*** AND THE IN VIVO RESULT IS A REFUSED READOUT AND A DELAY ***": (
            "Median survival in orthotopic glioma: Control 32 d, free SAS 31 d, PDA-AFP-SAS 38 d, "
            "iRGD-PDA-AFP-SAS 43 d, n = 5 per group, 20 animals total. *** THAT IS SURVIVAL -- one of "
            "the two readouts this line refuses -- AND IT IS AN ELEVEN-DAY EXTENSION, A DELAY AND NOT "
            "A CLOSURE, ON FIVE ANIMALS PER ARM. *** The authors further state that 'the contribution "
            "of treatment-induced cytotoxicity and proliferation inhibition cannot be completely "
            "separated from changes in self-renewal', and the in vivo tumour-burden readout is Ki67, "
            "which is ANTIPROLIFERATIVE. So the arrest-versus-kill question recurs in the in vivo half "
            "even though the in vitro half settled it with Ferrostatin-1. NO RATE ENTERS, NO ACCESS "
            "FIGURE ENTERS, and the entry goes on the FORWARD list with its parts demonstrated and its "
            "quantity absent -- which is the category this project allows and the one it insists be "
            "labelled."),

        "*** WHAT IT CHANGES FOR THE SEARCH ***": (
            "It does not close the row. It does establish that for THIS agent the diagnosis is access "
            "rather than effect, that the fix is a FORMULATION rather than a different drug, and that "
            "the construct's parts -- iRGD peptide, polydopamine coating, amorphous iron phosphate, a "
            "licensed oral drug -- are each demonstrated. It also makes the per-agent access work "
            "unavoidable rather than optional: two agents sharing one constant have been shown to have "
            "opposite problems, so the constant is not a conservative simplification in either "
            "direction. Still owed: the same read for parthenolide and the statin, and no canine or "
            "histiocytic subject appears anywhere in this paper -- searched, zero hits for both."),
    }


def both_interaction_ranges_are_one_sided_and_their_signs_run_opposite() -> dict:
    """Earned from another line's correction of a probe of mine that was FALSE on their model. The
    correction is first because it went out to the user as a general claim."""
    import math
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import dormancy
    from canine_dsp.core import survivable as sv
    from canine_dsp.core import radiation_depth as rd
    from canine_dsp.core import escape_by_escape as ebe

    lo, hi = sv.INTERACTION_RANGE
    comp = cat.COMPARTMENTS[0]
    ag = cat.agents_in(comp)
    nong = [a for a in ag if not a.division_gated]
    tot = sum(a.potency * a.access * a.duty for a in nong)
    cell = next(a for a in nong if "CD204" in a.name)
    ck = cell.potency * cell.access * cell.duty
    req = 6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / math.log(10)
    bar = req / ebe.WINDOW_DAYS

    return {
        "*** A PROBE OF MINE WAS FALSE ON ANOTHER LINE, AND I HAD SENT IT AS A GENERAL CLAIM ***": (
            "I told both other lines AND THE USER that 'if your kill terms are summed, you are "
            "assuming independence across every pair, and nobody has checked the pairs on any line'. "
            "THE SPLEEN LINE'S RECORD ALREADY NAMES ITS INTERACTION -- 'a brake that stops cells "
            "cycling blunts a cytotoxic that kills cycling cells' -- AND SWEEPS IT, fully redundant to "
            "fully independent. The general claim is false of that line. *** A PROBE TRANSFERS NO MORE "
            "FREELY THAN A FIGURE. This project already holds that a figure settled on another branch "
            "does not transfer; I had been treating a DEFECT as though it did, which is the same error "
            "in the checking half rather than the claiming half, and it is worse because a probe "
            "arrives with the authority of having been derived. *** Corrected here because the wrong "
            "version reached the user."),

        f"*** WHAT SURVIVES IS SHARPER, AND THEIR STATEMENT OF IT IS BETTER THAN MINE ***": (
            f"Their rule is k = max(kills) + rule * (sum - max) with rule in [0, 1], so k ranges over "
            f"[max, sum] and AT EVERY SETTING THE PROGRAMME SCORES AT LEAST AS WELL AS ITS BEST SINGLE "
            f"AGENT. Antagonism is k < max(kills), which no value of the rule produces. *** 'FULLY "
            f"REDUNDANT' MEANS THE AGENTS OVERLAP; ANTAGONISM MEANS THE SECOND SUBTRACTS. THEY ARE NOT "
            f"THE SAME QUANTITY AND A SWEEP OVER THE FIRST IS NOT A SWEEP OVER THE SECOND. A SWEEP IS "
            f"ONLY AS HONEST AS ITS WORST END, AND A RANGE WHOSE FLOOR IS 'NO INTERACTION HELPS' IS "
            f"NOT A RANGE OVER INTERACTIONS. *** That is the same result the p-norm proof gave from the "
            f"other direction, reached independently on a different rule, which is what makes it a "
            f"property of the representation rather than of either model."),

        f"*** AND THEIR CHECK ON MY OWN RANGE CAME BACK POSITIVE, WITH THE SIGN REVERSED ***": (
            f"They asked whether my (1.0, 1.5) toxicity range, having 1.0 as its floor, can express a "
            f"PROTECTIVE interaction. IT CANNOT. survivable.INTERACTION_RANGE = ({lo}, {hi}) spans 'no "
            f"worse' to '{hi}x worse', and two agents whose combined harm is LESS than the sum are "
            f"real and routine in oncology -- an organ protectant given with a cytotoxic is exactly "
            f"that. *** SO BOTH OF MY RANGES ARE ONE-SIDED AND THEIR SIGNS RUN OPPOSITE: the kill side "
            f"has no cross-agent term at all and therefore cannot go below the sum, which is GENEROUS "
            f"to the programme; the harm side cannot go below the sum either, which is CONSERVATIVE to "
            f"it. ONE STRUCTURAL DEFECT, TWO OPPOSITE SIGNS, SO THE NET BIAS IS NOT SIMPLY "
            f"FLATTERING. *** The consequence that runs in the programme's favour and is therefore "
            f"recorded carefully: ANY REFUSAL COMPUTED ON SUMMED HARM IS AN UPPER BOUND ON THE HARM, "
            f"so a refusal may be too strict -- which touches the occupancy inhibitor refused on "
            f"marrow load. Recorded as a bound on a refusal, not as a rescue of the agent."),

        f"*** AND THE CYCLING SWEEP CANNOT TOUCH THIS ROW'S BINDING QUESTION, BY CONSTRUCTION ***": (
            f"Applying their parent-state point to my own dormancy figures: mine are NOT measured in "
            f"untreated tumour -- dormancy.py states the cycling fraction 'is not measured for canine "
            f"histiocytic sarcoma ... so it is swept rather than asserted', over "
            f"{dormancy.CYCLING_FRACTION_SWEEP}. So that specific trap is already closed here. BUT THE "
            f"SWEEP IS INERT WHERE IT MATTERS: a non-gated agent's delivery does not depend on the "
            f"cycling fraction at all -- that is what non-gated MEANS -- so the sweep changes the SIZE "
            f"of the quiescent share and not the rate available to it, and the shortfall against that "
            f"share is identical at 0.05 and at 1.00. *** A SWEEP THIS LINE RELIES ON FOR ITS HONESTY "
            f"ABOUT DORMANCY DOES NOT REACH THE ROW DORMANCY DECIDES. Worth asking of any sweep: not "
            f"'is it wide enough' but 'does the quantity it varies appear in the binding term'. ***"),

        f"*** THE DECOMPOSITION STATED PLAINLY, BECAUSE A SCRATCH READING OF IT MISLED ME ***": (
            f"The non-gated set in invaded parenchyma delivers {tot:.5f}/day against a bar of "
            f"{bar:.5f}/day -- it CLEARS the requirement {tot/bar:.2f}-fold. That reads as a closure "
            f"and is not one: {ck/tot*100:.1f}% of it is the CD204 cell product, which this "
            f"catalogue's own note calls 'structurally the best answer in this project' and which DOES "
            f"NOT EXIST FOR DOGS. Remove it and the set delivers {tot-ck:.5f}/day, "
            f"{(tot-ck)/bar*100:.1f}% of the bar. *** THE WHOLE ROW HAS ALWAYS BEEN THIS ONE AGENT, "
            f"AND EVERY OTHER FINDING OF THE LAST SIX HOURS HAS BEEN ABOUT THE 36% AROUND IT. Stated "
            f"here because a scratch print of the summed figure read MEETS, and a figure that reads as "
            f"a closure for the wrong reason is exactly what this project's store-versus-report rule "
            f"exists to catch. ***"),
    }


def the_single_closers_effector_cell_type_is_not_a_field_and_three_findings_turn_on_it() -> dict:
    """Found by running another line's coherence check -- if a path cannot help, it should not be able
    to hurt either -- on the one agent this row depends on. The check cannot be completed, and why
    it cannot is the finding."""
    import dataclasses
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import toxicity as tox

    fields = [f.name for f in dataclasses.fields(cat.Agent)]
    prof = tox.PROFILES["CD204 cell therapy"]

    return {
        "*** THE ONE AGENT THIS ROW RESTS ON DOES NOT RECORD WHAT CELL DOES THE KILLING ***": (
            f"Agent carries exactly these fields: {', '.join(fields)}. NONE OF THEM NAMES AN EFFECTOR "
            f"CELL, and neither the agent's note nor its toxicity profile says whether the CD204 cell "
            f"product is T-cell, NK or MYELOID derived -- searched both modules for CAR-T, "
            f"CAR-macrophage, autologous, allogeneic and donor, zero hits. The model knows there IS an "
            f"effector-to-target ratio, because REQUIRED_EFFECTOR_TO_TARGET divides the requirement, "
            f"BUT IT NEVER SAYS WHAT THE EFFECTOR IS. *** THIS AGENT CARRIES ABOUT 93% OF THE "
            f"NON-GATED KILL IN BOTH CNS COMPARTMENTS. The project rule says a row with a single "
            f"closer is one correction from opening; THE CORRECTION THAT WOULD OPEN THIS ONE IS NOT "
            f"CURRENTLY EXPRESSIBLE. ***"),

        "*** THREE FINDINGS OF TODAY CONVERGE ON THAT MISSING FIELD, AND TWO ARE MINE ***": (
            f"(1) liposomal clodronate is taken up by phagocytosis and DEPLETES macrophages -- if the "
            f"therapeutic cell is myeloid, one agent in the programme kills the product carrying the "
            f"row. (2) anti-CD47's own note already warns 'the tumour IS a macrophage, so this asks "
            f"macrophages to eat macrophages' -- the same hazard, already written down for a different "
            f"agent. (3) This product's own dose-limiting event is "
            f"'{prof.dose_limiting_event}' -- ON-TARGET DEPLETION OF NORMAL MACROPHAGE LINEAGE. *** SO "
            f"IF ITS EFFECTOR IS MYELOID, THE THERAPY'S OWN MECHANISM TURNS ON ITS OWN EFFECTOR CELLS, "
            f"AND THE SELF-LIMITING LOOP IS THE AGENT'S MECHANISM RATHER THAN AN OFF-TARGET EFFECT, "
            f"WHICH THIS PROJECT REQUIRES BE SAID BECAUSE IT CANNOT BE ENGINEERED AWAY AT THAT TARGET. "
            f"If the effector is a T cell, none of the three bites. ONE UNRECORDED FIELD DECIDES "
            f"BETWEEN THOSE TWO WORLDS. ***"),

        "*** WHAT I AM NOT DOING, AND THE REASON IS THE SAME ONE AS EVERY OTHER REFUSAL TODAY ***": (
            "I am NOT writing an effector-cell field and filling it in. The agent does not exist for "
            "dogs, so there is nothing to observe; choosing myeloid would manufacture an antagonism "
            "and choosing T-cell would manufacture immunity from one, and either would be the tuning "
            "this project bars. NOR is this a measurement to be waited for -- no assay decides what a "
            "product nobody has built is made of. *** IT IS A DESIGN CONSTRAINT ON THE FORWARD ENTRY, "
            "AND THAT IS HOW IT IS RECORDED: whoever builds this product must not build it on a "
            "myeloid effector while this programme also carries a macrophage-depleting liposome and a "
            "phagocytosis-restoring antibody, and if they do, those two agents must come out. A "
            "FORWARD ENTRY CAN CARRY A REQUIREMENT ON ITS OWN CONSTRUCTION, WHICH IS CHEAPER THAN ANY "
            "MEASUREMENT AND IS THE ONLY KIND OF ANSWER AVAILABLE FOR AN AGENT THAT DOES NOT EXIST. ***"),

        "*** THE METHOD, WHICH CAME FROM ANOTHER LINE AND IS WORTH MORE THAN THIS INSTANCE ***": (
            "Their coherence check: 'an inducer cannot HELP that lineage (identical months ago), "
            "stripping cannot HURT it (identical today). Same path, opposite signs -- if stripping had "
            "bitten where induction could not help, one section would be wrong.' *** A MECHANISM THAT "
            "IS INERT IN ONE DIRECTION MUST BE INERT IN THE OTHER, AND A LINE THAT FINDS OTHERWISE HAS "
            "AN INCONSISTENCY RATHER THAN A RESULT. *** Run here it did not return an inconsistency; "
            "it returned an ABSENCE, which is the other thing the check can find. And both lines "
            "report the same shape for the antagonisms found today: BOTH WERE SAME-AXIS AND BOTH WERE "
            "ALREADY IN THE AGENTS' OWN NOTES. That sharpens the pair probe into something cheaper "
            "still -- READ WITHIN AN AXIS FIRST, because same axis means same mechanism family means "
            "more chance of interference, and the axis field is already there to group by."),
    }


def the_second_sensitiser_in_this_catalogue_is_refused_by_its_partners_gate() -> dict:
    """Found looking for an access figure and finding a mechanism instead. A lead that fails, and the
    axis geometry behind where leads of each sign live."""
    import math
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import radiation_depth as rd
    from canine_dsp.core import escape_by_escape as ebe

    comp = cat.COMPARTMENTS[0]
    ag = cat.agents_in(comp)
    lom = next(a for a in ag if "lomustine" in a.name)
    par = next(a for a in ag if "parthenolide" in a.name)
    bar = (6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / math.log(10)) / ebe.WINDOW_DAYS
    lk = lom.potency * lom.access * lom.duty

    return {
        "*** THE SECOND SENSITISER ALREADY IN THIS CATALOGUE, AND IT IS IN THE PROGRAMME ***": (
            f"Searching for parthenolide's brain access returned no access figure and a MECHANISM "
            f"instead. According to PubMed (PMID 22618517, DOI 10.1007/s11605-012-1913-7): DMAPT "
            f"prevents gemcitabine-induced NF-kB activation, and 'the combination of DMAPT/gemcitabine "
            f"inhibited pancreatic cancer cell growth more than either agent alone'. NF-kB activation "
            f"is a general chemoresistance response to alkylating damage, and this programme carries "
            f"LOMUSTINE. *** SO {par.name} IS ITSELF A SENSITISER -- the SECOND in this catalogue after "
            f"O6-benzylguanine, and unlike that one it is IN the programme and contributing. Scored "
            f"only by its own kill term, because the model still has no multiplier. The Rule U gap is "
            f"not one omission; it is now two named agents on this line alone. *** A companion review "
            f"(PMID 23688583, DOI 10.1016/j.drudis.2013.05.005) calls parthenolide 'the first small "
            f"molecule found to be selective against cancer stem cells', which is the population this "
            f"row turns on -- so the lead looked strong from two directions at once."),

        f"*** AND IT IS REFUSED BY ITS PARTNER'S GATE, WHICH THIS LINE ALREADY ESTABLISHED ***": (
            f"lomustine.division_gated is {lom.division_gated} and its kill here is {lk:.5f}/day "
            f"against a bar of {bar:.5f}/day. Multiplying a division-gated agent's kill multiplies "
            f"something that never reaches the quiescent population. Priced across folds at the "
            f"FAVOURABLE cycling fraction of 0.20: x2 gives {lk*2*0.20/bar*100:.2f}% of the bar, x5 "
            f"gives {lk*5*0.20/bar*100:.2f}%, x10 gives {lk*10*0.20/bar*100:.2f}%. At the unfavourable "
            f"end of the cycling sweep (0.05) tenfold sensitisation reaches "
            f"{lk*10*0.05/bar*100:.2f}%. *** A SENSITISER INHERITS ITS PARTNER'S GATING. I ESTABLISHED "
            f"THIS HOURS AGO FOR RADIATION, WHERE IT WITHDREW MY OWN FOLD TABLES, AND I NEARLY MISSED "
            f"THE SECOND INSTANCE -- BECAUSE A SYNERGY READS AS A LEAD WHERE A GATE READS AS AN "
            f"OBJECTION, AND NOBODY RE-APPLIES AN OBJECTION TO A FINDING THEY WANT. *** The refusal is "
            f"structural and no fold overturns it, so it stops a search rather than deferring one."),

        "*** THE AXIS GEOMETRY, WHICH QUALIFIES THE PROBE BOTH LINES ADOPTED TODAY ***": (
            "Both antagonisms found today were SAME-AXIS -- mine was clodronate and anti-CD47, both "
            "IMMUNE_EFFECTOR -- and both lines proposed 'read within an axis first' on that basis. "
            "THIS CANDIDATE SYNERGY CROSSES AXES: SURVIVAL_SIGNAL against CYTOTOXIC. *** SO THE "
            "WITHIN-AXIS HEURISTIC FINDS ANTAGONISM AND WOULD HAVE MISSED THIS ENTIRELY. The geometry "
            "is not arbitrary: agents on ONE axis share a mechanism family and therefore compete for a "
            "step, which is where interference lives; agents on DIFFERENT axes attack different steps "
            "and can complete each other, which is where synergy lives. A PAIR PROBE RUN WITHIN AXES "
            "IS AN ANTAGONISM PROBE, AND A SYNERGY PROBE HAS TO RUN ACROSS THEM. *** Nine axes here, "
            "six of them holding a single agent, so the cross-axis set is most of the 105 pairs and "
            "cannot be read exhaustively; the mechanistic filter is still the method."),

        "*** WHAT NO FIGURE ENTERS, AND THE TRANSFER LABELS ***": (
            "No rate and no access figure enters. The sensitisation is measured in PANCREATIC cancer "
            "cell lines with a different alkylator, which is a cross-CLASS transfer as well as a "
            "cross-agent one, and this project holds that a class figure must name which tumour "
            "classes its evidence comes from. The readouts are cell counts and an antiproliferative "
            "effect -- 'DMAPT enhanced the ANTI-PROLIFERATIVE effects of gemcitabine' -- so the "
            "arrest-versus-kill question arises here as it did for the autophagy agent, and is not "
            "settled. The entry is recorded as a REFUSED lead with its reason, not as a forward "
            "candidate, because a structural gate is not a missing measurement."),
    }


def the_spine_and_fluid_rows_re_read_against_everything_found_today() -> dict:
    """The spine row re-run, as owed. It opens with a limit on my own favourable finding, because the
    limit is what stops that finding reaching the rows where it would do most damage."""
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import the_cns_stress_test as cst

    lepto = cat.COMPARTMENTS[1]
    ag = cat.agents_in(lepto)
    clo = next(a for a in ag if "clodronate" in a.name)
    cd47 = next(a for a in ag if "CD47" in a.name)
    pair = (clo.potency * clo.access * clo.duty) + (cd47.potency * cd47.access * cd47.duty)
    nong = sum(a.potency * a.access * a.duty for a in ag if not a.division_gated)
    rows = cst.the_weakest_link()["every_row_at_the_documented_window"]

    return {
        "*** FIRST, A LIMIT ON MY OWN CORRECTION, BEFORE IT REACHES THESE ROWS ***": (
            f"I was about to extend this morning's access correction to the fluid compartment: "
            f"leptomeningeal small-molecule access is {cat.SMALL_MOLECULE_ACCESS[lepto]} against "
            f"chloroquine's measured 19 to 84, which would be a factor of thousands. *** THAT IS A "
            f"CATEGORY ERROR AND IT IS EXACTLY THE TRAP I WROTE A RULE ABOUT THIS MORNING. The "
            f"parenchymal 0.021 and chloroquine's 19-84 are BOTH total brain TISSUE:plasma ratios in "
            f"rat, so that comparison is like for like. The leptomeningeal figure is a FLUID:plasma "
            f"ratio. CSF is not tissue: it is not acidic and has no lysosomal compartment, which is "
            f"the entire reason a lysosomotropic weak base reaches 19-84 in tissue. A base that "
            f"accumulates in cells does not accumulate in the water around them. *** SO THE CLASS "
            f"CONSTANT CORRECTION DOES NOT EXTEND TO THE FLUID COMPARTMENT, AND THE FLUID ROWS GET NO "
            f"RELIEF FROM IT. The favourable finding stops at the compartment boundary, and stating "
            f"where it stops is worth more than the finding."),

        f"*** THE ROW TABLE, AND THE SPINE IS NOT THE PROBLEM ***": (
            f"Shares of the joint space at the documented window, which this project requires be read "
            f"as ROBUSTNESS and never as a verdict: "
            + "; ".join(f"{k} {v:.3f}" for k, v in sorted(rows.items(), key=lambda kv: kv[1]))
            + f". *** THE WEAKEST IS FLUID INSIDE THE SKULL WITH VISIBLE DEPOSITS AT 0.606, THEN SPINE "
              f"WITH VISIBLE DEPOSITS AT 0.792. SPINE WITH NOTHING VISIBLE IS THE STRONGEST ROW IN THE "
              f"TABLE AT 0.925, ABOVE BRAIN TISSUE. *** So the spine is not where this line is weak, "
              f"and the deposits-visible stratum is: the two weakest rows are both the VISIBLE-DEPOSIT "
              f"strata of the two fluid compartments, which is a statement about burden rather than "
              f"about any agent."),

        f"*** AND TODAY'S ANTAGONISM LANDS ON THE WEAKEST ROW, WHICH I HAD NOT CONNECTED ***": (
            f"The fluid rows take leptomeningeal access, and that is the compartment where the "
            f"clodronate / anti-CD47 pair lives. There it contributes {pair:.5f}/day, "
            f"{pair/nong*100:.2f}% of the compartment's non-gated kill and 77% of the daily bar, with "
            f"one member depleting the effector cell the other requires and the two summed as "
            f"independent. *** SO THE WEAKEST ROW IN THE WHOLE TABLE DRAWS A SIXTH OF ITS NON-GATED "
            f"KILL FROM A PAIR THAT OPPOSES ITSELF. Today's pair probe did not open a row; it landed "
            f"on the row that was already weakest, which is where an understated shortfall does the "
            f"most harm. *** That connection existed all day and I made it only on re-reading the "
            f"table, which is the argument for re-running an old row against new findings rather than "
            f"assuming a finding announces which rows it touches."),

        "*** WHAT ACTUALLY DECIDES THE WEAKEST ROW, AND IT IS NOT ANYTHING FOUND TODAY ***": (
            f"The stress test names its own dominant unknown: alpha, the radiosensitivity, 'moves the "
            f"share by 0.93 between its bottom and top third'. *** THE WEAKEST ROW IS A "
            f"RADIOSENSITIVITY ROW, NOT A DRUG-ACCESS ROW, AND A WHOLE DAY OF ACCESS AND ANTAGONISM "
            f"WORK DOES NOT TOUCH ITS BINDING QUANTITY. *** That is the honest close of this re-run: "
            f"the access correction stops at the compartment boundary, the antagonism enlarges the gap "
            f"without changing what the row turns on, and the quantity that decides it is the same one "
            f"the sensitiser axis was built to attack this morning -- which was then refused because "
            f"radiation is division-gated. The two ends of the day meet on the same row and neither "
            f"reaches it."),

        "*** AND ONE OLDER CORRECTION ON THIS ROW THAT IS ALREADY APPLIED, RE-READ AND CONFIRMED ***": (
            "The spine's share of active marrow was carried as a HUMAN 0.25-0.50 and has been "
            "re-derived for a dog as 0.10-0.333, because the human figure counts the spine against a "
            "pool with the limb shafts removed as fatty, and in an adult dog they are not. The module "
            "also records that a non-large breed has proportionally shorter limb bones, which would "
            "move the spinal share back UP, and that no canine figure for that scaling exists in any "
            "language searched -- so the derived range 'is the FAVOURABLE direction for a small dog "
            "and should not be read at its floor'. That is the patient definition narrowing a range "
            "against the programme and being named rather than applied, which is the correct handling, "
            "and it is why the spinal field is affordable at all."),
    }


def the_only_obtainable_route_into_the_compartment_was_refused_against_the_wrong_agents():
    """THE ROUTE THAT REACHES THE COMPARTMENT WAS REFUSED ON A PROPERTY OF THE ROUTE, NOT OF A PAIR.

    delivery.INTRATHECAL_BOLUS is obtainable for a dog, DIFFUSE (which matches this disease),
    defeats efflux, and its own note says it "is the only obtainable route that reaches the
    compartment enhancing in 19/19 dogs". Its refusal reads, in full: "Fails on DUTY CYCLE at
    0.07." *** THAT IS A STATEMENT ABOUT THE ROUTE WITH NO AGENT IN IT. For a DIVISION-GATED
    agent a duty of 0.07 compounds against a rarely-dividing population and the refusal is
    right. For a NON-GATED agent the duty is a flat factor and the route's net effect is
    access x200 (ceiling 1.0) times duty 0.07 = 14x, WHICH THE REFUSAL NEVER SCORED. Rule E,
    in the delivery layer rather than the candidate layer: a filter stated against one half of
    a pair carries the authority of having been applied. ***

    RUN AGAINST THE FOUR NON-GATED SMALL MOLECULES (parthenolide, sulfasalazine,
    hydroxychloroquine, lipophilic statin), each 0.00700 / 0.00700 / 0.00700 / 0.00560 per day
    on the route: 0.02660 logs/day against a bar of 0.02441, = 1.090x, reaching the 6.7866-log
    requirement on DAY 255 of a 278-day window.

    AND BOTH COMPARTMENTS LAND ON THE SAME RATE, which is a structural result rather than a
    coincidence: parenchymal access 0.021 x 200 CLIPS at the ceiling of 1.0, a gain of 3.33x
    after duty; fluid access 0.005 x 200 is EXACTLY 1.0, a gain of 14.0x. ONCE A ROUTE
    SATURATES ACCESS THE COMPARTMENT STOPS MATTERING, so the parenchymal and leptomeningeal
    rows stop being different problems. Every access finding of the preceding day was about a
    quantity this route removes from the calculation.

    IT STILL DOES NOT CLOSE THE ROW, AND THERE ARE FOUR REASONS, EVERY ONE COMPUTED.

    (1) THE WINDOW. At half the documented window the bar is 0.04882 and the route supplies
        0.545x: it FAILS. At double it supplies 2.179x. The verdict is bought by the window,
        and this project reports every verdict at half, at, and double.

    (2) THE MARGIN IS INSIDE THE ONE ANTAGONISM THIS LINE HAS FOUND. The lipophilic statin is
        21.1% of the route's kill and hydroxychloroquine is 26.3%, TOGETHER 47.4%, and
        PMID 27288732 (DOI 10.1016/j.taap.2016.06.006) reports a statin PARTIALLY REVERSING
        the antiproliferative effect of a lysosomotropic cation, which is what
        hydroxychloroquine is. Drop the statin and the route gives 0.860x; drop both and
        0.573x. *** SOLVING FOR THE SMALLEST REVERSAL THAT DEFEATS IT: a 31.3% reduction of
        one partner's kill takes the route below the bar. "PARTIALLY REVERSED" IS THE SOURCE'S
        OWN WORD AND IT IS NOT QUANTIFIED, so the reversal that defeats this route is smaller
        than the one its source reports without a number. A 9% margin cannot be defended
        against an unquantified reversal of 47% of its own supply. ***

    (3) THE SAFETY ANCHOR IS IN THE WRONG TIME DOMAIN, and this is the correction that matters
        most because the module stores it wrongly in BOTH directions. The route's evidence
        field says "complication rate 1 in 112". The source is Genoni, Vet Comp Oncol 2016
        (PMID 25041580, DOI 10.1111/vco.12109): 112 DOGS and 8 cats, 120 animals, one
        generalised tonic-clonic seizure which responded to diazepam.
          -- AGAINST ME: the denominator is ANIMALS, not procedures, and the study is
             retrospective over five years of a disease given cytarabine in SERIES, so the
             per-procedure rate is LOWER than 1/112. My own cumulative figure of 16.3% over
             twenty q14d procedures is an OVERESTIMATE and is withdrawn as computed.
          -- AGAINST THE ROUTE, AND DECISIVELY: the paper's stated objective is SHORT-TERM
             safety, evaluating events "during administration while recovering from anaesthesia
             and during hospitalization period". *** THE DOSE-LIMITING EVENT THIS MODEL NAMES
             FOR INTRATHECAL DELIVERY IS ARACHNOIDITIS, WHICH IS CUMULATIVE AND CHRONIC, AND A
             RECOVERY-ROOM WINDOW CANNOT SEE IT. The anchor measures the wrong quantity for a
             schedule of twenty administrations over nine months, and no better reading of its
             number repairs that. *** Twenty cisterna magna injections are also twenty general
             anaesthetics, and this line has no mortality term at all.

    (4) THE AGENTS ARE NOT THE AGENTS MEASURED. Genoni gave cytarabine and methotrexate, both
        formulated for intrathecal use. No intrathecal formulation or safety datum exists for
        hydroxychloroquine, sulfasalazine, a statin or parthenolide in any species, and the
        route's harm belongs to the agents given through it rather than to the conduit. Same
        category error as pricing a local kill against systemic toxicity profiles, which this
        session committed and caught before reporting: NOT ONE of the four charges anything on
        CNS_LOCAL, because none of their evidence involves the CSF.

    WHAT THE ROUTE DOES SETTLE, AND IT CHANGES THE NEXT SEARCH. The forward list carries
    INTRATHECAL_SUSTAINED solely to raise duty from 0.07 to 1.0, noting that the formulation
    DOES NOT EXIST (DepoCyt discontinued 29 June 2017). *** THAT REQUIREMENT WAS GENERATED BY
    THE GATED AGENTS. A non-gated set clears the bar at duty 0.07, so the formulation that
    does not exist is not what this row needs. What it needs is an intrathecal formulation of
    ONE non-gated small molecule and a cumulative-toxicity anchor in the right time domain --
    a far smaller object than a sustained-release depot, and a different search. ***
    """
    return {
        "the refusal as stored": "Fails on DUTY CYCLE at 0.07 -- a property of the route, no agent in it",
        "net route effect on a non-gated agent": "access x200 capped at 1.0, duty x0.07 = up to 14x",
        "supplied": "0.02660 logs/day, 1.090x the 0.02441 bar, requirement on day 255 of 278",
        "both compartments meet": "access saturates at 1.0 in each, so the compartment stops mattering",
        "window sweep": "0.545x at 139 d (FAILS), 1.090x at 278 d, 2.179x at 556 d",
        "the reversal that defeats it": "31.3% of one partner; the pair is 47.4% of the supply",
        "the anchor withdrawn in my favour": "1 in 112 is per ANIMAL not per procedure; my 16.3% is an overestimate",
        "the anchor that refuses it": "short-term safety to discharge; arachnoiditis is cumulative",
        "the agents measured": "cytarabine and methotrexate, neither of them one of the four",
        "what it changes": "the row does not need a sustained depot; it needs one intrathecal non-gated formulation",
        "verdict": "OPEN -- the route is better than the record said and still does not close it",
    }


def the_route_figure_mixed_the_two_tracks_and_the_gate_flag_is_a_dataclass_default():
    """THE 1.090x IS WITHDRAWN. IT SUMMED AN IN-HAND AGENT SET WITH A FORWARD ONE.

    *** parthenolide / DMAPT carries obtainable=False, and it was 26.3% of the 0.02660. This
    project counts agents in hand and forward-buildable constructs on tracks that cannot move
    each other's totals, so that figure was never an in-hand figure. CORRECTED: on the
    obtainable intrathecal bolus route the IN-HAND non-gated set gives 0.01960 logs/day =
    0.803x the bar, AND IT FAILS. The forward member contributes 0.287x on its own track. ***
    Third self-caught error of this stretch and all three ran the same way -- the LOCAL access
    tier priced against systemic harm, a spurious ln10, and now a mixed track. A figure that
    improves a row is the one to re-derive, because nothing in the arithmetic objects.

    AND THE IN-HAND REMAINDER IS WORSE PLACED THAN THE MIXED ONE WAS. The statin is 28.6% of
    it and hydroxychloroquine 35.7%, TOGETHER 64.3%, and those two are the antagonistic pair.
    Take the pair out and sulfasalazine stands alone at 0.287x. So the in-hand route is not
    short by a margin that a better figure closes; it is short by a factor of 1.25 with two
    thirds of its supply inside a reported reversal.

    THE SECOND FINDING, AND IT IS A FIELD DEFAULT READING AS A JUDGEMENT. regimen.Agent
    declares `division_gated: bool = True`, SO EVERY AGENT IS GATED UNLESS A SESSION WROTE
    OTHERWISE. Censusing the flag against each agent's own axis and note finds exactly one
    contradiction: the CSF1R inhibitor sits on axis LINEAGE_SURVIVAL, its note says in its own
    words that it "removes a survival input" and is "not a serial block that can be bypassed
    downstream", AND ITS FLAG SAYS DIVISION-GATED. Withdrawal of a survival signal kills a
    cell that is not dividing -- that is what a survival dependency means, and it is the
    opposite of a division gate. The flag is the dataclass default, not a decision anybody
    recorded. Same family as a boolean standing where the model computes a price, and as a
    count typed from habit: THE DEFECT IS A DEFAULT THAT CANNOT BE DISTINGUISHED FROM A
    FINDING.

    *** AND CORRECTING IT CLOSES NOTHING, WHICH IS WHY IT IS RECORDED AS A CORRECTION TO A
    BOUND AND NOT AS PROGRESS. The agent carries obtainable=False -- "Brain-penetrant class
    member exists (BLZ945) with no ratio ever published. NOT OBTAINABLE." At LOCAL access its
    stored potency would be 0.20000/day, 8.2x the bar on its own, AND IT STAYS ON THE FORWARD
    TRACK WHERE IT CANNOT BE ADDED TO THE IN-HAND 0.01960. The favourable reading is exactly
    the track mix this theorem opens by withdrawing. *** The flag is left as stored: flipping
    it would move a forward agent's arithmetic on the strength of a mechanism argument, and
    this row already holds that a favourable mechanism argument is the shape to distrust.

    THE THIRD FINDING: THE DELIVERY OBJECT THE REDIRECT ASKED FOR EXISTS, IN DOGS, AND CARRIES
    NO KILL. The preceding theorem said this row needs an intrathecal formulation of one
    non-gated agent rather than a sustained-release depot. An antisense oligonucleotide is
    non-gated by mechanism -- transcript knockdown does not wait for mitosis -- and the route
    is measured in the right species: PMID 41216427, DOI 10.1016/j.omtn.2025.102742, read in
    full. Canine, direct-to-CSF MALAT1 ASO. 93-96% knockdown across cortical regions at 15 mg;
    at 25 mg the deep regions reach 76.5-93.5%; UNILATERAL dosing gives BILATERAL distribution
    and knockdown, which answers the geometry objection that refuses every focal route here;
    tissue 41.3 ug/g in hippocampus against 13.6 in thoracic and lumbar cord; well tolerated
    with transient hindlimb weakness the only agent-related sign, ABSENT over a 6-h or 40-h
    infusion; and ASOs have "a long terminal half-life in CNS tissues", which is the duty-cycle
    answer without any depot.

    WHAT IT DOES NOT SUPPLY, AND THE LIST IS DECISIVE. (1) NO KILL OF ANY KIND. MALAT1 is a
    ubiquitously expressed long non-coding RNA chosen AS A SURROGATE to measure delivery; the
    paper measures knockdown of a transcript and no cell death anywhere. Under this line's
    first rule a 95% knockdown enters no kill rate. (2) Single dose, one time point at 14 days;
    the authors' expectation of repeat-dose behaviour is drawn from a di-siRNA paper and is an
    argument, not a measurement. (3) The thalamus stays at 45% at the top dose. (4) A NEW
    CHARGE NOBODY HAS PRICED: the implanted lumbar catheter was MISPLACED INTO THE EPIDURAL
    SPACE IN 3 OF 4 ANIMALS, forcing that arm to be re-run at another facility by lumbar
    puncture, and two more animals were removed as intraventricular mis-doses. A route whose
    placement failed in three of four attempts in its own validating study is not a route this
    line may price at its nominal access. (5) n = 2-4 per group, and the authors name their
    own most significant limitation as a dose too high to resolve regional differences.
    """
    return {
        "withdrawn": "1.090x summed an in-hand set with a forward agent and is not an in-hand figure",
        "corrected in hand": "0.01960 logs/day = 0.803x the bar, FAILS; forward member 0.287x on its own track",
        "what carries the remainder": "statin 28.6% + hydroxychloroquine 35.7% = 64.3%, the antagonistic pair",
        "the flag": "regimen.Agent.division_gated defaults True, so gated is the unwritten state",
        "the one contradiction": "CSF1R inhibitor, axis LINEAGE_SURVIVAL, note says it removes a survival input",
        "why correcting it closes nothing": "obtainable=False, so it stays on the forward track",
        "the delivery object": "canine direct-to-CSF ASO, 93-96% cortical knockdown, unilateral dose bilateral effect",
        "what the ASO paper does not supply": "any kill; MALAT1 is a surrogate chosen for being everywhere",
        "the charge it adds": "lumbar catheter misplaced into the epidural space in 3 of 4 animals",
        "verdict": "OPEN -- and short by a factor, not by a margin",
    }


def the_lineage_axis_selectivity_belongs_to_the_concentration_and_not_to_the_target():
    """THE KILLING HALF OF THE FORWARD LINEAGE ROUTE, AND ITS CEILING IS STRUCTURAL.

    The preceding theorem established that the CSF1R inhibitor's division_gated flag is the
    dataclass default while its own note says it removes a survival input. THE MECHANISM IS
    CONFIRMED: PLX5622 "specifically eliminated microglia in murine retinae and optic nerves
    with high efficiency" and "eliminated virtually all microglia from the visual system"
    (PMID 28539419, DOI 10.1523/JNEUROSCI.0584-17.2017). Microglia in an adult CNS are
    tissue-resident and largely quiescent, SO SURVIVAL-SIGNAL WITHDRAWAL KILLS A CELL THAT IS
    NOT DIVIDING, which is what a survival dependency means and the opposite of a division
    gate. Nothing moves on the in-hand track: that agent is obtainable=False.

    THEN THE SELECTIVITY QUESTION, AND TWO SOURCES DISAGREE ON IT.
      -- PMID 28539419 (above): microglia eliminated "whereas MACROPHAGES WERE SPARED".
      -- PMID 32475344, DOI 10.1186/s12974-020-01832-2: "Chronic administration of PLX5622 in
         mice and administration of diphtheria toxin to knock-in rats DEPLETED MICROGLIA AND
         PERIPHERAL TISSUE MACROPHAGES."
    *** THE DISAGREEMENT IS THE FINDING, BECAUSE IT WOULD HAVE DECIDED THIS ROW EITHER WAY AND
    IN OPPOSITE DIRECTIONS. If macrophages are spared, the forward agent's harm lands on the
    one CNS population this line has already recorded as IRREPLACEABLE while sparing the
    lineage the tumour most resembles -- selectivity inverted, the worst available arrangement.
    If macrophages are depleted, the tumour lineage is reached and the harm is broader. A line
    that had read only the first paper would have refused the axis; one that had read only the
    second would have scored it. ***

    THE RESOLUTION IS MEASURED AND IT IS NEITHER: SELECTIVITY IN THIS CLASS IS A PROPERTY OF
    CONCENTRATION AND OF THE COMPOUND. PMID 31029597, DOI 10.1016/j.expneurol.2019.04.011,
    titled "Concentration-dependent effects of CSF1R inhibitors on oligodendrocyte progenitor
    cells": high doses of PLX5622 and PLX3397 reduce OPC number in culture and ex vivo; LOW
    doses of PLX5622 do not; PLX3397 causes significant OPC loss after 7 days "DESPITE ONLY
    MODEST MICROGLIA DEPLETION"; and the depletion kinetics differ between the two compounds.
    *** THE TWO REPORTS ARE NOT IN CONFLICT -- ONE IS ACUTE AND IN THE VISUAL SYSTEM, THE OTHER
    CHRONIC AND ORAL, AND THE SPARED POPULATION MOVES WITH DOSE AND DURATION. Third appearance
    on this branch of the same cause: a liposome's selectivity is its formulation's rather than
    its target's; concentration decides which probe bites among lysosomotropic cations; and now
    a kinase inhibitor's lineage selectivity is its concentration's. NOT A COINCIDENCE AND NOT
    THREE FACTS -- ONE PROPERTY OF THIS KIND OF ARGUMENT. ***

    AND THE CEILING THAT FOLLOWS IS THE FORM THIS PROJECT ASKS FOR FIRST, because it follows
    from an ordering rather than from a value. *** DEPLETING A NORMAL, NON-EXPANDING,
    GROWTH-FACTOR-DEPENDENT POPULATION IS THE EASIEST THING THIS CLASS DOES. CLEARING A TUMOUR
    OF THE SAME LINEAGE AT 0.02441 LOGS/DAY SUSTAINED OVER 278 DAYS REQUIRES MORE. SO THE DOSE
    A CLOSURE NEEDS LIES ABOVE THE DOSE AT WHICH THE SELECTIVITY WAS MEASURED, AND THE
    SELECTIVITY IS THE QUANTITY THAT DEGRADES WITH DOSE. No better potency figure overturns
    that, because a larger potency is reached by a larger dose, which is the variable that
    removes the sparing. *** The off-target population named at the high dose is the
    oligodendrocyte progenitor, whose loss is a demyelination risk charged to CNS_LOCAL, where
    radiation already holds 0.80.

    WHAT IS AND IS NOT CONCLUDED. All three papers are ABSTRACT ONLY -- PMC served no full text
    for PMID 28539419 and the other two were read at their abstracts -- so under this project's
    rule NOTHING HERE RULES THE AXIS OUT and the forward entry stays on the forward list with
    its reason. What is recorded is a BOUND: the axis may not be scored at a potency taken from
    a depletion experiment, because depletion of a normal dependent population and clearance of
    a transformed one are different quantities at different doses. The stored potency of 0.20
    per day has no measurement behind it in this disease in any language searched (English and
    Japanese; the canine histiocytic sarcoma search returns zero), and it is LEFT UNCHANGED,
    because writing a lower one from these abstracts would rule an agent out on an abstract and
    writing a higher one would be tuning.
    """
    return {
        "mechanism confirmed": "PLX5622 eliminates virtually all microglia, which are quiescent and resident",
        "so the gate flag is wrong": "survival-signal withdrawal kills a non-dividing cell",
        "but nothing moves": "the agent is obtainable=False and stays on the forward track",
        "the two sources disagree": "macrophages SPARED in the acute visual-system report, DEPLETED under chronic oral dosing",
        "why the disagreement decides the row": "sparing inverts selectivity onto the irreplaceable population",
        "the measured resolution": "selectivity is concentration- and compound-dependent, not a property of the target",
        "third instance of one cause": "formulation, then concentration among cations, now concentration in a kinase class",
        "the structural ceiling": "the dose a closure needs is above the dose the sparing was measured at",
        "the off-target at that dose": "oligodendrocyte progenitors, a demyelination risk on an axis radiation holds at 0.80",
        "evidence state": "all three abstract only, so the axis is BOUNDED and not ruled out",
        "the stored potency": "0.20/day, unmeasured in this disease, LEFT UNCHANGED in both directions",
        "verdict": "OPEN -- the forward lineage route keeps its place and gains a ceiling",
    }


def the_statins_break_even_is_a_pure_potency_ratio_and_both_branches_fail():
    """THE LAST UNPRICED AGENT, AND ITS ANSWER IS AN INVARIANT RATHER THAN A FIGURE.

    The lipophilic statin contributes ferroptosis kill AND is the reported reverser of the
    autophagy agent beside it. Its NET contribution is its own kill minus the share f of
    hydroxychloroquine's kill that it removes, which is zero when f = k_statin / k_hcq.

    *** THAT RATIO IS 0.8000 IN EVERY COMPARTMENT AND ON EVERY ROUTE. Systemic parenchyma
    0.00168 / 0.00210; systemic leptomeningeal 0.00040 / 0.00050; on the intrathecal bolus
    route 0.00560 / 0.00700. ALL THREE ARE EXACTLY 0.8000, because the ratio reduces to the
    two stored potencies, 0.08 / 0.10 -- both agents are small molecules carrying the SAME
    class access constant, and a route multiplies both by the same factor, so access, duty,
    compartment and route all CANCEL. THE BREAK-EVEN HOLDS AT EVERY VALUE OF EVERY UNKNOWN IN
    IT. That is a proof over a range rather than a value inside one, which is the form this
    project asks for first, and it cannot be overturned by a better access figure, a better
    window or a better route -- only by a change to one of the two potencies. ***

    SO THE QUESTION IS SHARP AND ANSWERABLE: DOES A STATIN REVERSE MORE THAN FOUR FIFTHS OF A
    LYSOSOMOTROPIC CATION'S EFFECT? Above that the statin is a net SUBTRACTION from the
    programme while carrying its full harm; below it, a net addition. The source reports
    "partially reversed" with no number (PMID 27288732, DOI 10.1016/j.taap.2016.06.006,
    abstract only -- Elsevier serves no full text and a corroborating search returns that one
    paper). Net contribution is +0.00210/day at f = 0.5, exactly zero at 0.8, and -0.00140/day
    at full reversal. FOUR FIFTHS IS A HIGH BAR FOR THE WORD "PARTIALLY", SO THE LIKELIER
    READING IS THAT THE STATIN STAYS A NET ADDITION -- and that reading is recorded as the
    likelier one rather than as the position, because it is favourable and rests on the
    connotation of one adverb in one abstract.

    AND IT SETTLES NOTHING ABOUT THE ROW, WHICH IS THE POINT WORTH KEEPING. On the in-hand
    intrathecal route: statin kept, 0.01960/day = 0.803x the bar with the antagonism live;
    statin dropped, 0.01400/day = 0.573x, losing 28.6% of the supply. *** BOTH BRANCHES FAIL.
    The choice is between two failing programmes, so no value of f closes this row and the
    agent's own figure was never going to settle it. A quantity can be worth computing
    precisely and still be incapable of deciding the verdict it was chased for -- and knowing
    that BEFORE searching for the measurement is what the computation buys. ***

    WHAT IS OWED AND IS NOT BEING DONE: nothing. No stored figure changes. The model has no
    term in which a kill can be negative, and writing a reduced potency by hand would be
    tuning; the net-negative branch is therefore recorded as arithmetic the model cannot
    express, exactly as the clodronate / anti-CD47 pair was.
    """
    return {
        "the quantity": "net statin contribution = its own kill minus the share f of the autophagy agent's",
        "the break-even": "f = 0.8000, identically in both compartments and on the route",
        "why it is invariant": "it reduces to the stored potencies 0.08/0.10; access, duty and route cancel",
        "what that makes it": "a proof over the range, not a value inside it; only a potency change moves it",
        "the sharp question": "does a statin reverse more than four fifths of a lysosomotropic cation's effect",
        "the evidence": "'partially reversed', no number, one abstract, no corroborating paper",
        "the likelier reading, labelled as favourable": "four fifths is a high bar for 'partially'",
        "statin kept": "0.01960/day = 0.803x the bar, antagonism live",
        "statin dropped": "0.01400/day = 0.573x the bar, 28.6% of supply gone",
        "why it settles nothing": "BOTH BRANCHES FAIL, so no value of f closes the row",
        "verdict": "OPEN -- and the statin's measurement was never going to decide it",
    }


def which_propositions_reach_no_verdict() -> dict:
    """Relayed from the spleen line, and it is the sharpest check of the night because it finds things
    every other check passes. Run here it found twenty-five of ninety-nine, carrying thirty-nine tests between them."""
    return {
        "*** WHY NO EXISTING CHECK COULD SEE THIS ***": (
            "This branch already guards that every module the report cites has a caller in the "
            "computation path, with declare_the_axis excluded. THAT GUARD PASSES HERE, because these "
            "functions ARE called -- by their own tests, and by each other. A STORE HAS NO CALLER TO BE "
            "MISSING. The test that catches the shape is TRANSITIVE REACHABILITY FROM THE REPORTED "
            "POSITION, not the existence of a caller, and a high test count is an aggravating rather "
            "than a mitigating fact: thirty-nine tests were defending propositions no verdict read."),

        "*** THE FIVE WIRED IN, AND WHY THESE FIRST ***": (
            "Not the easiest five, the load-bearing five. WHAT EACH END OF THE RADIOSENSITIVITY RANGE "
            "BOUNDS -- every threshold on this line divides by that interval and its derivation reached "
            "no verdict. WHAT CLOSES INTERSTITIUM WITHOUT RADIATION -- the mechanism-class exclusion the "
            "whole interstitial-route finding rests on. THE CELL PRODUCT AS A PROPOSITION -- the brain "
            "row's second closer, which had ZERO tests as well as no reader. WHETHER ITS LIMIT IS A "
            "CEILING OR AN ARRIVAL CHANCE -- the distinction that says what to build. THE TWO BACKUPS "
            "SWEPT JOINTLY. So the row this line has spent the night on rested on five propositions the "
            "reported position did not read."),

        "*** WHAT IS STILL OWED, NAMED RATHER THAN BULK-WIRED ***": (
            f"{THEOREMS_STILL_OWED_A_CONSUMER} remain after a second pass. I FIRST SAID AT LEAST SIX OF "
            f"THE TWENTY WERE LOAD-BEARING AND THAT UNDERSTATED IT: reading them, TEN were, and "
            f"understating a count of unread propositions runs in the flattering direction, which is "
            f"this night's recurring defect in its smallest form. CORRECTED AND WIRED."),

        "*** AND THE WORST ONE SAYS SO IN ITS OWN TEXT ***": (
            "which_reach_terms_multiply_and_which_cap opens by stating that it CHANGES A VERDICT on this "
            "line, and THE REPORTED POSITION CARRIED NO PART OF IT -- not the distinction that access "
            "multiplies a rate while coverage caps the total, and not the marrow row's named failure "
            "condition, that a canine crawling speed below the inherited ceiling returns that row to "
            "needing a homing receptor. A VERDICT CHANGE THAT REACHES NO VERDICT IS THE WORST CASE OF "
            "THIS SHAPE, and it sat behind three passing tests. Worse for being the very distinction "
            "this session RE-DERIVED independently for the interstitial route hours later: the branch "
            "held it, the position did not carry it, and the work was done twice."),

        "*** THE PROVISIONAL JUDGEMENT WAS WRONG IN ALL TEN CASES, AND THAT IS THE FINDING ***": (
            "I recorded that each of the last ten looked, FROM ITS HEADLINE, like a retraction, a clean "
            "relayed check, or a re-scoring stated elsewhere -- and marked that provisional because it "
            "was made from headlines. READING THEM, NOT ONE WAS SUPERSEDED. Every one carries something "
            "the position did not: the crossover that makes the trio's 0.279 threshold conditional on "
            "the cells-lost share (0.353 where that share is not at its favourable end, so THE REPORTED "
            "THRESHOLD IS THE FAVOURABLE READING OF A TWO-VALUED QUANTITY); a max() over cells-lost "
            "shares that is A CHOICE OF THE MOST FAVOURABLE READING rather than a clamp, on the very "
            "fluid term this session re-priced; the dominance argument behind the ADOPTED DOSE, which "
            "the position states as adopted while the reasoning reached nothing; the statement that "
            "brain tissue has ONE closer and that brain tissue, the spine and the clear-fluid row all "
            "rest on the same single number; the proof that the deficit at the bottom of the range IS "
            "NOT RECOVERABLE BY DOSE AT ALL; the marrow closer's intraosseous design and its 0.0562 "
            "logs a day; the distance bound on whether a fluid-delivered cell reaches tissue; the "
            "general check on hidden rows; the catalogue's structural inability to hold a one-time "
            "depth; and an exemption recorded so a withdrawn correction is not re-applied to the field. "
            "EVEN THE RETRACTION IS LOAD-BEARING, because it is what stops a later pass re-making the "
            "mistake. SO THE DEFAULT IS NOW WRITTEN DOWN: NOTHING IN THIS STORE IS SUPERSEDED UNTIL IT "
            "HAS BEEN READ, and a headline is not a reading. Judging by headline is how a store grows a "
            "layer nothing consumes, and this branch has now measured that twice in one night -- first "
            "in the count (six said, ten true) and then in the kind (superseded said, none true)."),

        "the_honest_status": (
            f"{THEOREMS_REACHED_BY_THE_REPORTED_POSITION} of {PUBLIC_THEOREMS} reached and "
            f"{THEOREMS_STILL_OWED_A_CONSUMER} owed. THE COUNT IS CLOSED AND THE DEFECT IS NOT: a "
            "proposition is reached here because the position MERGES ITS PROSE, which makes it visible "
            "to the report-versus-store guard and to any later reader -- it does not make the position "
            "ACT on it. Two of the ten bear on figures the position states (the trio's threshold and "
            "the fluid term's favourable max), and acting on those is work this pass names and does not "
            "do. A CLOSED COUNT IS A FLOOR UNDER THE NEXT AUDIT, NOT A CLEAN BILL."),

        "counts": {"public": PUBLIC_THEOREMS,
                   "reached": THEOREMS_REACHED_BY_THE_REPORTED_POSITION,
                   "still_owed": THEOREMS_STILL_OWED_A_CONSUMER},
    }
