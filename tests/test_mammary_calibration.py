"""The model against this disease's own measured results."""
from __future__ import annotations

import numpy as np
import pytest

from canine_dsp.mammary_evidence import LEDGER

from canine_dsp import mammary_calibration as ca
from canine_dsp import mammary_closure as cl
from canine_dsp import mammary_model as mm
from canine_dsp import mammary_net_survival as ns


def test_every_measured_result_is_read_as_the_range_its_denominator_supports():
    """Never as a point. Two events in 26 dogs support 1.6% to 22.5%, and a model judged against
    7.7% would be judged against a precision the count does not have."""
    for r in ca.ranges():
        lo, hi = r["range the count supports"]
        assert lo <= r["point"] <= hi
        assert hi > lo, "a count must produce an interval, not a point"
    wide = [r for r in ca.ranges() if r["dogs"] < 30][0]
    narrow = [r for r in ca.ranges() if r["dogs"] > 300][0]
    w = wide["range the count supports"]
    n_ = narrow["range the count supports"]
    assert (w[1] - w[0]) > (n_[1] - n_[0]), "a smaller denominator must give a wider range"


def test_the_two_halves_of_the_model_no_longer_contradict_each_other():
    """The survival half fits a cure fraction; the clearing half used to charge every dog a
    residual burden of at least a thousand cells, with no mass at zero. A dog cannot be both."""
    d = mm.draw_shared(np.random.default_rng(7), 6000)
    for stage in ("stage 0", "stage IIIB"):
        p = mm.burden_path(cl.RECORDED, "operated field", np.random.default_rng(7), d, (), stage)
        fitted = float(ns.SURGERY_ALONE[stage].cure_fraction)
        assert abs(p["share the operation already cured"] - fitted) < 0.03


def test_a_prediction_is_never_compared_with_a_measurement_from_another_arm():
    """The fault that made entry 9's first two tests pass on a coincidence. The guard raises."""
    anchor = [a for a in ca.MEASURED if a["adjuvant"]][0]
    with pytest.raises(ca.ArmMismatch, match="adjuvant"):
        ca._check_same_arm(anchor, None, adjuvant=False)
    stage_specific = {**anchor, "stage": "stage 0"}
    with pytest.raises(ca.ArmMismatch, match="stage-match"):
        ca._check_same_arm(stage_specific, "stage IIIB", adjuvant=True)


def test_a_mixed_anchor_is_met_by_a_prediction_mixed_over_the_same_strata():
    w = ca._stage_weights()
    assert abs(sum(w.values()) - 1.0) < 1e-9
    assert set(w) == set(ns.SURGERY_ALONE), "every stratum must carry a weight or the mix is wrong"
    # and the weights are measured, not invented
    for stage, key in ca.STAGE_PREVALENCE.items():
        assert LEDGER.get(f"prevalence.{key}", "test").grade == "MEASURED"


def test_two_calibration_tests_fail_and_the_cause_is_narrowed_to_one_candidate():
    """Entry 10 blamed the cure fraction and was wrong: pi=0 is a fit that SUCCEEDED, since a pure
    exponential through stage I's one-year point predicts its published median almost exactly. The
    faulty input was the growth rate. Two tests still fail and the remaining candidate is named."""
    failing = ca.failing(n=8000)
    assert len(failing) == 2, [f["test"] for f in failing]
    assert all(("any progression" in f["test"]) or ("local recurrence" in f["test"])
               for f in failing)
    # the diagnosis entry 10 got wrong, asserted so it cannot be re-adopted
    for stage, at_one_year, median in (("stage I", 0.86, 1720), ("stage II", 0.76, 1181)):
        lam = -np.log(at_one_year) / 365.0
        pure = float(np.exp(-lam * median))
        assert abs(pure - 0.5) < 0.1, (
            f"{stage}: a pure exponential through its one-year point lands at {pure:.3f} against a "
            f"published 0.500, so the zero plateau is a fit that succeeded, not a default taken")


def test_the_horizon_is_part_of_the_arm():
    """The third kind of mismatch, found after stage and adjuvant. A lifetime state is not a
    two-year event, and every cohort here reports a two-year outcome."""
    anchor = ca.MEASURED[0]
    assert anchor["days"] == 730
    with pytest.raises(ca.ArmMismatch, match="two-year event"):
        ca._check_same_arm(anchor, None, False, 3650)
    # and the prediction is now time-bounded, so the growth rate reaches it
    short = ca.recurrence_predicted(stage="stage I", n=4000, treated=False,
                                    days=730)["predicted recurrence"]
    long = ca.recurrence_predicted(stage="stage I", n=4000, treated=False,
                                   days=3650)["predicted recurrence"]
    assert long > short, "a longer horizon must find more recurrences, or the clock is not wired in"


def test_the_difference_between_the_arms_is_now_reproduced():
    """Entry 9 called this failure structural -- 'the clearing half asks a binary question'. Half
    of it was the horizon: once recurrence is a timed event, a programme that delays detection
    registers."""
    t = [x for x in ca.tests(n=8000) if "DIFFERENCE" in x["test"]][0]
    assert t["inside"], f"model says {t['model says']:.3f}, needs {t['measured range']}"


def test_the_comparator_curve_itself_is_correct_and_that_was_checked():
    """An error can understate STANDARD CARE, flattering nothing and so escaping every check that
    hunts for programme-flattering inputs. This line's whole stage argument is a comparison against
    surgery alone, so the comparator gets the same scrutiny as the programme."""
    for stage, at_one_year, median in (("stage I", 0.86, 1720), ("stage II", 0.76, 1181),
                                       ("stage IIIA", 0.45, 348)):
        c = ns.SURGERY_ALONE[stage]
        assert abs(float(c.cancer_survival(365)) - at_one_year) < 0.06
        hit = [t for t in range(1, 4000) if float(c.cancer_survival(t)) <= 0.5][:1]
        assert hit and abs(hit[0] - median) <= 2, (
            f"{stage}: the fitted curve must still reproduce its own published median")


def test_nothing_was_tuned_to_make_a_test_pass():
    """The delivered kill is what a tuner would have reached for. It is untouched. The REQUIREMENT
    moved, and only because growth was made per stratum on its own evidence -- which made the
    verdict worse in four strata of five, so it is a correction and not a tune.

    ENTRY 31: THIS ASSERTION WAS ITSELF PINNED, which is the fault it exists to catch. It read
    `abs(delivered - 0.4800) < 0.01`, a TWO-SIDED band, and sat 54% of the way to failing. Entry
    30's relapse correction takes the delivered kill to 0.460, which breaks it -- and the cheap
    repair would have been to edit 0.4800 to 0.460, i.e. to tune the test instead of the model,
    inside the test written to forbid tuning. A guard must not be pinned to the quantity it
    guards. The direction is what this test actually means: a tuner raises the delivered kill
    toward the requirement, so an upward move is the fault and a downward move is a correction.
    One-sided from here, with the baseline named and dated.
    """
    THE_FIGURE_WHEN_THIS_TEST_WAS_WRITTEN = 0.4800
    delivered = cl.what_the_catalogue_supplies()["kappa delivered"]
    assert delivered <= THE_FIGURE_WHEN_THIS_TEST_WAS_WRITTEN + 0.01, (
        f"the delivered kill has RISEN to {delivered:.4f} from {THE_FIGURE_WHEN_THIS_TEST_WAS_WRITTEN}. "
        "That is the direction a tune moves it, toward the requirement. A rise needs a written "
        "reason in the status document, not a new number here")
    by_stage = cl.the_requirement_by_stage()
    assert by_stage["stage IIIB"]["kappa needed"] < 1.3301, (
        "stage IIIB is where the old single rate came from, so its requirement should be close to "
        "the old one")
    for stage in ("stage 0", "stage I", "stage II", "stage IIIA"):
        assert by_stage[stage]["kappa needed"] > 1.3301, (
            f"{stage}: the correction must make the requirement HARDER than the figure taken from "
            f"the fastest stratum, or the direction is wrong")
    assert by_stage["stage 0"]["how many times stronger the programme would have to be"] > 8.5


def test_the_burden_enters_from_both_ends_and_is_coupled():
    """ONE UNKNOWN ENTERING THE ARITHMETIC FROM BOTH ENDS, from the histiocyte line. The residual
    burden is the numerator of the requirement AND the term each stratum's growth rate is derived
    from, so drawing it twice independently gets the spread wrong. Coupled, kappa = 1 + B*T_med /
    ((lethal - B) * T) and the ln(10) cancels. Checked against the uncoupled form at both ends."""
    import math
    for stage in ("stage 0", "stage I", "stage II", "stage IIIA", "stage IIIB"):
        t_med = math.log(2.0) / ns.SURGERY_ALONE[stage].hazard_per_day
        for b in (3.0, 6.0, 9.0):
            want = 1.0 + b * t_med / ((11.25 - b) * 540.0)
            got = cl.requirement_with_the_burden_coupled(b, stage=stage)
            assert abs(got - want) < 1e-9, f"{stage} at 10^{b:.0f}"
    # the two forms must AGREE at the burden the growth rate was centred on, and diverge away from it
    centre = cl.requirement_with_the_burden_coupled(6.0, stage="stage I")
    assert abs(centre - cl.kill_required(6.0, stage="stage I")["kappa needed"]) < 0.01
    assert cl.requirement_with_the_burden_coupled(9.0, stage="stage I") > 2.0 * cl.kill_required(
        9.0, stage="stage I")["kappa needed"] * 0.9, "the high end must diverge, and upward"


def test_nothing_clears_anywhere_in_the_burden_band():
    """Report across the band, not at one end. The verdict must not depend on where in the burden
    prior the residual sits -- if it did, the headline would be a statement about that prior."""
    delivered = cl.what_the_catalogue_supplies()["kappa delivered"]
    for stage in ("stage 0", "stage I", "stage II", "stage IIIA", "stage IIIB"):
        easiest = cl.requirement_with_the_burden_coupled(3.0, stage=stage)
        assert easiest > delivered, (
            f"{stage}: clears at the most favourable corner of the band, so the headline would be "
            f"a statement about the burden prior rather than about the programme")


def test_earlier_detection_does_not_rescue_the_early_strata():
    """Wes's standing assumption is "assuming early detection", so it is computed, not assumed. Two
    logs of screening benefit is what the histiocyte line measured for its own surveillance."""
    r = cl.does_earlier_detection_rescue_the_early_strata()
    delivered = cl.what_the_catalogue_supplies()["kappa delivered"]
    assert r["screening is worth about two logs"]["to"] > delivered, (
        "if screening closed the gap the verdict would have to say so")
    assert r["screening is worth about two logs"]["to"] < r["screening is worth about two logs"][
        "from"], "screening must make the requirement easier, or the sign is wrong"


def test_no_credited_agent_shares_the_growth_bars_cohort():
    """When a growth bar's cohort also had an agent that is credited separately, the same effect is
    counted twice. The five bars come from chocteau2019; no agent's kill may cite it."""
    from canine_dsp import mammary_catalogue as cat
    bars = set()
    for k in LEDGER.keys():
        if k.startswith("nh.cancer_death_1y") or k.startswith("nh.median_css_days"):
            bars |= set(LEDGER.get(k, "the double-entry check").sources)
    assert bars, "the check must find the bars, or it passes vacuously"
    for a in cat.AGENTS:
        kk = getattr(a, "kill_key", None)
        if kk and kk in LEDGER.keys():
            shared = set(LEDGER.get(kk, "the double-entry check").sources) & bars
            assert not shared, (
                f"{a.key}: its kill and the growth bars both rest on {sorted(shared)}, so the "
                f"operation's or the drug's effect is counted on both sides")


def test_arrest_is_not_mis_scored_here_and_the_identity_is_mechanism_agnostic():
    """From the bladder line: killing subtracts from the growth rate, arresting multiplies it, and
    scoring an arrest as an absolute kill against a shrinking baseline credits it with nothing. That
    CANNOT happen here, because the model is normalised by growth. Proven by putting both mechanisms
    through the identity and showing they agree -- so applying their correction here would be wrong."""
    import math
    g, t0 = 0.0077, 1000.0
    for k in (0.002, 0.004, 0.006):          # a killing agent at absolute rate k
        t = t0 * g / (g - k)
        assert abs((1 - t0 / t) - k / g) < 1e-12
    for a in (0.26, 0.52, 0.88):             # an arresting agent removing fraction a of growth
        t = t0 / (1 - a)
        assert abs((1 - t0 / t) - a) < 1e-12


def test_arrest_cannot_sum_past_one_and_the_uncapped_share_is_named():
    """The constraint their finding DOES expose: arrest is bounded by 1.0 because you cannot remove
    150% of a growth rate, so a kappa whose evidence is a lengthened survival time has a hard ceiling
    however much drug is given. Closure needs at least one agent that can pass 1.0."""
    r = cl.the_ceiling_arrest_imposes()
    split = r["by how it was measured"]
    # the per-agent figures are reported rounded, so the split reconciles to that precision
    assert abs(sum(split.values()) - r["delivered in total"]) < 0.005, "the split must be exhaustive"
    assert split["unclassified"] == 0.0, "every scored agent must have its evidence type recorded"
    assert r["can exceed 1.0 because it is a kill"] == 0.0, (
        "EVERY part of the sustained kill is capped at 1.0 by mechanism. Entry 15 reported 0.034 as "
        "uncapped on the strength of lapatinib's concentration measurement; the code contradicted "
        "that, because its kappa is borrowed from the survival-derived cytotoxic class and the "
        "concentration sets only access. If this stops being zero, say which code path changed")
    assert not r["can any of the SUSTAINED kill pass 1.0"]
    assert r["hardest requirement in any stratum"] > 1.0, (
        "if any stratum needed less than 1.0 a pure arrest could close it and the ceiling would not "
        "bind")


def test_the_cure_fraction_is_a_state_of_each_dog_not_one_parameter():
    """From the bone line: one burden and one growth rate per dog predicts that no dog is ever free
    of disease. The cured share must be heterogeneity BETWEEN dogs, drawn per dog."""
    rng = np.random.default_rng(1)
    for stage in ("stage 0", "stage II", "stage IIIB"):
        drawn = mm._not_cured_by_the_operation(rng, 20000, stage)
        assert len(set(drawn.tolist())) == 2, f"{stage}: must be a per-dog state, not one value"
        want = 1.0 - ns.SURGERY_ALONE[stage].cure_fraction
        assert abs(float(drawn.mean()) - want) < 0.02, f"{stage}: drawn share must match the fit"


def test_the_comparator_tail_is_fitted_to_measured_points_not_guessed():
    """An understated comparator flatters every programme, including one reported as too weak. Each
    stratum's surgery-alone curve must be fitted to that stratum's OWN published numbers."""
    for stage, f in ns.SURGERY_ALONE.items():
        assert "cancer death at one year" in f.fitted_to, f"{stage}: no measured anchor"
        assert 0.0 <= float(f.cancer_survival(730)) <= 1.0
    # and it must not be understated: the low stages carry a large measured tail, which is what makes
    # adding anything to them hard rather than easy
    assert float(ns.SURGERY_ALONE["stage 0"].cancer_survival(730)) > 0.85



def test_the_two_kill_axes_are_reported_together():
    """The kappa sum holds only ONE of the two axes. A one-off log-kill is genuinely uncapped and
    never appears in it, so reading the kappa sum as the whole kill understates the catalogue --
    bed_gene_transfer reads 0.000 there while delivering 2.00 natural logs."""
    r = cl.the_two_axes(stage="stage II")
    assert r["sum of those"] > 2.0, "the one-off axis is not empty, and the kappa sum omits it"
    assert not r["route one: sum kappa above 1.0 keeps the curve falling"]
    assert not r["route two: one-offs clear the whole burden at t=0"]
    # and the operation must not be double-counted on the one-off axis
    logs = r["one-off log-kills, in natural logs (uncapped)"]
    assert logs["mastectomy"] == 0.0, "the operation is already inside the starting burden"


def test_the_two_axes_report_is_scored_over_the_stratum_it_names():
    """This report filtered `only_at_sites` and never `only_in_stages`, so it credited every agent
    in every stratum -- including the two early strata entry 17 found to be 73x over-credited.

    A stratum report that cannot be moved by an agent scoped out of that stratum is not a stratum
    report. The check is a SWING, not a reading.
    """
    import dataclasses
    import canine_dsp.mammary_catalogue as cat
    stages = ("stage 0", "stage I", "stage II", "stage IIIA", "stage IIIB")
    credited = {s: set(cl.the_two_axes(stage=s)[
        "sustained kill, as a multiple of growth (capped at 1.0 by arrest)"]) for s in stages}

    # Every agent credited in a stratum must be allowed in it.
    for s, keys in credited.items():
        for k in keys:
            allowed = cat.agent(k).only_in_stages
            assert not allowed or s in allowed, (
                f"{k} is credited in {s} but its cohort only covers {allowed}")

    # The early strata must be credited STRICTLY LESS than the late ones, or the scope is inert.
    assert credited["stage 0"] < credited["stage IIIB"], (
        "stage 0 must be credited a strict subset of stage IIIB's agents; if the sets are equal "
        "the stage filter is not being applied")

    # And the swing: cutting a stratum-scoped agent's kill must move its own strata and no others.
    store = LEDGER._inputs
    firocoxib = cat.agent("firocoxib")
    base = {s: cl.the_two_axes(stage=s)["sum of it"] for s in stages}
    orig = store[firocoxib.kill_key]
    store[firocoxib.kill_key] = dataclasses.replace(
        orig, value=(orig.value[0] * 0.25, orig.value[1] * 0.25))
    try:
        moved = {s: abs(cl.the_two_axes(stage=s)["sum of it"] - base[s]) > 1e-9 for s in stages}
    finally:
        store[firocoxib.kill_key] = orig
    for s in stages:
        assert moved[s] == (s in firocoxib.only_in_stages), (
            f"swinging firocoxib {'moved' if moved[s] else 'did not move'} {s}, but its cohort "
            f"covers {firocoxib.only_in_stages}")


def test_the_virus_is_reported_under_both_readings_against_one_growth_draw():
    """A kappa derived from a growth rate must be compared against the SAME growth rate, or a fast
    tumour's drug is scored against a slow tumour's growth. Both sides here read one stratum's g."""
    for stage in ("stage I", "stage II", "stage IIIB"):
        r = cl.the_virus_under_both_readings(stage)
        weak = r["readings"]["weakest of the 11 dogs"]
        strong = r["readings"]["strongest of the 11"]
        assert weak["as a sustained rate, kappa"] > 1.0, (
            "even the weakest responder passes 1.0, which no survival-derived kill can do")
        assert strong["as a sustained rate, kappa"] > weak["as a sustained rate, kappa"]
        # the spread is BETWEEN DOGS, not parameter uncertainty, so the weak end is the operative
        # figure and the strong end is what is possible -- never the other way round
        assert not weak["clears this stratum as a sustained rate"]
        assert strong["clears this stratum as a sustained rate"]


def test_every_kill_is_scored_only_where_its_cohort_lives():
    """A FIFTH ARM MISMATCH, THE STAGE, ON THE EFFICACY SIDE. Entry 9 found stage mismatching on the
    calibration side and it was never checked on the kill side: every kappa was credited in every
    stratum while the cohorts behind them are stage-specific. The reductio is decisive -- firocoxib's
    kappa of 0.89 was measured against a 63-day surgery-alone comparator in ADVANCED disease, and
    kappa = 1 - T0/T means that in stage 0, where surgery alone runs to 1,564 days, the same 0.89
    implies a survival of 14,220 days. Thirty-nine years for a dog."""
    from canine_dsp import mammary_catalogue as cat
    for key in ("cytokine_vaccine", "bed_gene_transfer", "firocoxib", "in_situ_cpmv"):
        assert cat.agent(key).only_in_stages, (
            f"{key}: its cohort is stage-specific, so it must not be credited in every stratum")
    for key in ("cytokine_vaccine", "bed_gene_transfer", "firocoxib"):
        assert "stage 0" not in cat.agent(key).only_in_stages, (
            f"{key} has no stage 0 dogs behind it")
        assert "stage I" not in cat.agent(key).only_in_stages
    by_stage = cl.the_requirement_by_stage()
    early = by_stage["stage 0"]["kappa delivered"]
    late = by_stage["stage IIIB"]["kappa delivered"]
    assert late > 5 * early, (
        "the catalogue is best evidenced where the disease is WORST and nearly unevidenced where it "
        "is most curable; if that inverts, say which cohort changed")
    assert by_stage["stage 0"]["how many times stronger the programme would have to be"] > 50.0


def test_holding_is_distinguished_from_clearing():
    """Two lines re-scored on this: holding (kill matches growth, burden stops rising) and clearing
    (burden driven to zero) come apart, and a stored result with no clearing field conflates them.
    The first thing to say here is that NOTHING HOLDS -- the clearing excess is a second question."""
    r = cl.holding_and_clearing()
    assert not r["holds anywhere"], (
        "if any stratum now holds, the headline changes from 'the burden rises' to 'it is held but "
        "not cleared', which is a different claim")
    assert not r["clears anywhere"]
    for stage, v in r["by stratum"].items():
        assert v["holding threshold"] == 1.0
        assert v["clearing threshold"] > 1.0
        key = "clearing excess as a fraction of this stratum's own growth bar"
        assert abs(v[key] - (v["clearing threshold"] - 1.0)) < 1e-12
    # the excess is a property of the dosing window and the burden, so it must FALL as growth rises
    excess = [r["by stratum"][s]["clearing excess as a fraction of this stratum's own growth bar"]
              for s in ("stage 0", "stage II", "stage IIIA", "stage IIIB")]
    assert excess == sorted(excess, reverse=True), (
        "a faster tumour needs a smaller multiple of its own larger growth rate, so the excess must "
        "fall from stage 0 to stage IIIB")


def test_the_systemic_shrinkage_agent_is_scoped_and_its_response_rate_is_kept_visible():
    """The oral metabolic agent is the only measured shrinkage here that is also SYSTEMIC, which is
    why it is worth more than the injected virus: a tablet reaches a deposit nobody can find. Its
    cohort is also the only non-advanced one, so it is the one kill creditable where entry 17 emptied
    the strata. Not in stage 0, because every dog in the cohort had a measurable tumour."""
    from canine_dsp import mammary_catalogue as cat
    a = cat.agent("dichloroacetate")
    assert "stage 0" not in a.only_in_stages, "an in-situ carcinoma is not a measurable tumour"
    assert "stage I" in a.only_in_stages, (
        "this is the only kill with an early-stage cohort behind it; if it stops being credited "
        "there, stage I has nothing but an agent whose trials found no survival difference")
    resp = LEDGER.get("response.dichloroacetate", "the response-state check")
    assert resp.value == (6, 16), (
        "restricted to the malignant dogs: three of the nine responders were benign by the paper's "
        "own per-case table, and this line's scope makes a benign tumour a precursor state")
    # and it must not be gated on finding out which dogs respond (Wes's standing rule)
    note = (LEDGER.get("kill.dichloroacetate_shrinkage", "x").note or "").lower()
    assert "never gated" in note or "both states" in note


def test_a_proliferation_ic50_cannot_be_counted_as_an_uncapped_kill():
    """The re-derivation a sibling line proposes needs a CYTOTOXIC endpoint, and this line has none.

    The method is sound: a laboratory potency against the free level achievable in a dog turns a
    survival-derived figure into a concentration-against-potency one without a new trial. Lapatinib
    has both halves here, so the move is available. But the potency assay measured the concentration
    that HALVES PROLIFERATION, whose maximum possible effect is total arrest -- kappa 1.0 exactly.
    So the re-derivation lands back at the same ceiling, and the reason is mechanistic.
    """
    r = cl.potency_endpoints()
    assert r["could carry an uncapped kill"] == (), (
        "a potency figure may only be called uncapped if its assay endpoint was cytotoxic")
    for key, row in r["by figure"].items():
        assert row["endpoint"] in ("cytostatic", "cytotoxic"), key
        assert row["why"], f"{key} must say how its endpoint was read"

    # The one figure here is read off a proliferation assay, and the ledger's own words say so.
    ic50 = LEDGER.get("access.lapatinib_ic50_canine_mammary_cells", "the endpoint check")
    assert "proliferation" in ic50.what.lower(), (
        "if this input's wording changes, the cytostatic classification must be re-read, not kept")


def test_a_one_off_depth_is_charged_only_to_the_dogs_in_the_responding_state():
    """A kill measured in responders is not a kill every dog gets.

    The repair is NOT to multiply the depth by the response rate, which would charge every dog a
    fraction of a response nobody had. It is to draw the STATE per dog and charge a non-responder
    ZERO, because the paper records that dog's tumour as stable or growing.
    """
    import canine_dsp.mammary_catalogue as cat
    import canine_dsp.mammary_model as mm

    for a in cat.AGENTS:
        if a.kill_kind != cat.ONE_OFF:
            continue
        # Every one-off agent either names its cohort's response rate or is on the list of agents
        # credited to every dog, with a reason. Silence is not allowed.
        assert a.responds_in or a.key in mm.ONE_OFF_CREDITED_TO_EVERY_DOG, (
            f"{a.key} carries a one-off depth with neither a response rate nor a stated reason "
            f"for charging every dog")

    # The gate must BITE, not merely exist: the two agents whose cohorts held non-responders must
    # charge a real share of dogs nothing at all.
    rng = np.random.default_rng(11)
    for key, least_zero in (("dichloroacetate", 0.40), ("bed_gene_transfer", 0.10)):
        agent = next(a for a in cat.AGENTS if a.key == key)
        charged = mm._one_off_logs(agent, rng, 40000)
        share_zero = float((charged == 0.0).mean())
        assert share_zero >= least_zero, (
            f"{key}: only {share_zero:.0%} of dogs are charged zero; its cohort's response rate "
            f"says the non-responding state is commoner than that")
        responder_depth = LEDGER.get(agent.kill_key, "the responding-state check").draw(
            np.random.default_rng(11), 40000)
        assert charged.mean() < responder_depth.mean(), (
            f"{key}: charging the responding state must deliver LESS than crediting every dog")

    # The virus is the control: every dog in its cohort responded, so the gate is inert BY
    # MEASUREMENT. It must still be asked, and 11 dogs may not be read as a certainty.
    virus = next(a for a in cat.AGENTS if a.key == "in_situ_cpmv")
    assert virus.responds_in, "the gate must be asked of the universal-response agent too"
    rate = LEDGER.get(virus.responds_in, "the responding-state check")
    assert rate.value == (11, 11)
    drawn = rate.draw(np.random.default_rng(3), 20000)
    assert drawn.max() <= 1.0 and drawn.mean() < 1.0, (
        "eleven of eleven is not a measured certainty; the posterior must sit below 1")


def test_the_epistemic_and_aleatory_axes_are_separated_and_decompose():
    """Entry 18's finding, fixed, and the fix is sharper than the finding.

    The clearing condition is binary, so within one drawn world the programme clears everybody or
    nobody. The epistemic axis therefore decides WHETHER a world clears and the aleatory axis
    decides WHICH dogs were uncured; the mixed scalar is their product, which describes no world.
    """
    import canine_dsp.mammary_net_survival as ns
    mc = ca

    for stage in ("stage 0", "stage IIIB"):
        r = mc.nested_recurrence(treated=False, stage=stage, outer=120, inner=300)
        uncured = 1.0 - float(ns.SURGERY_ALONE[stage].cure_fraction)
        lo, hi = r["share of dogs, 5th to 95th world"]

        # No world may predict a recurrence share above its own uncured fraction, bar binomial
        # noise at 300 dogs: a dog the operation cured cannot recur.
        assert hi <= uncured + 0.06, (
            f"{stage}: the 95th-percentile world predicts {hi:.3f} against an uncured fraction of "
            f"{uncured:.3f}; a cured dog cannot recur, so the axes are still entangled")

        # The separation must be VISIBLE, i.e. the function must report a spread and not a point.
        assert lo <= r["share of dogs, median world"] <= hi
        assert "lower bound" in r["what is still mixed"].lower(), (
            "the per-agent kill draws remain on the inner axis and the result must say so")

    # Stage 0 is the case that proves the category error: the median world predicts nobody recurs,
    # while the mixed scalar is non-zero. An average over a bimodal distribution falls in the gap.
    r0 = mc.nested_recurrence(treated=False, stage="stage 0", outer=120, inner=300)
    assert r0["share of dogs, median world"] < r0["mixed scalar, for comparison"], (
        "at stage 0 the mixed scalar must exceed the median world; that gap IS the category error")


def test_the_calibrations_graded_on_the_median_world_split_one_pass_one_fail():
    """Entry 24: re-testing the two failures in the form entry 23 says is correct.

    The grade is the MEDIAN world, never overlap with the tail -- a prior wide enough to touch any
    measurement would "predict" everything.
    """
    mc = ca
    progression = mc.does_any_world_predict_the_measurement(
        "any progression", treated=False, outer=120, inner=200)
    assert progression["median world inside the measurement"], (
        "the surgery-alone arm must calibrate at the median world; its earlier failure was the "
        "smeared scalar, not the model")
    assert not progression["the old scalar test passed"], (
        "the point of entry 24 is that the scalar failed where the median world passes; if the "
        "scalar now passes too, this test no longer demonstrates anything")

    recurrence = mc.does_any_world_predict_the_measurement(
        "local recurrence", treated=True, outer=120, inner=200)
    assert not recurrence["median world inside the measurement"], (
        "the treated arm must STILL fail; its cause is structural and is not fixed by separating "
        "the axes")
    assert "tail" in recurrence["grade"] or "no world" in recurrence["grade"]

    # THE CAUSE, shown rather than asserted: the programme moves the predicted recurrence by about
    # one point, because the clearing condition is binary and a kill below 1.0 x growth clears
    # nobody. The trial measured the slowing, which this model cannot represent at all.
    gap = abs(progression["median world"] - recurrence["median world"])
    assert gap < 0.05, (
        f"the treated and untreated arms differ by {gap:.3f}; the failure is attributed to the "
        f"binary clearing condition precisely because that gap is near zero, so if the programme "
        f"starts moving the prediction this attribution must be re-derived")


def test_the_hazard_shape_test_is_reported_as_inconclusive_rather_than_as_support():
    """The bone line's shape test, run here, and the result must not be overstated.

    The point estimate is a rising hazard, which would suit this line's verdict. The interval
    crosses 1, so the arm cannot distinguish it from a mildly falling one. Reporting the point
    estimate as support would be grading an absence of statistical power as evidence.
    """
    import canine_dsp.mammary_net_survival as ns
    r = ns.hazard_shape()
    lo, hi = r["shape, 5th to 95th"]
    assert lo < 1.0 < hi, (
        "if the interval stops crossing 1 this result becomes decidable and the reading below "
        "must be re-derived rather than left as 'inconclusive'")
    assert not r["the test is decisive"]
    assert "INCONCLUSIVE" in r["reading"]
    assert "does not exclude it" in r["reading"], (
        "the reading must say the signature is not excluded, not merely that it was not found")
    # And the limit of the comparator must stay on the record: two points carry no shape.
    assert "TWO published points" in r["what it cannot say"]


def test_the_verdict_does_not_rest_on_barring_a_kill_from_an_early_stratum():
    """An over-conservative input is as wrong as a flattering one, and less likely to be audited.

    Entry 17 BARS an advanced-stage kill from an early stratum. Barring is stronger than bounding,
    so the question is whether the verdict depends on it. It does not, and the reason is competing
    mortality: in stage 0 the entire prize available to any drug is 4.6 points of two-year survival.
    """
    r = cl.barring_against_bounding()
    per = r["per stratum"]

    for stage, v in per.items():
        assert v["best possible at 2y"] >= v["alive at 2y any cause"], (
            f"{stage}: curing the cancer cannot lower survival; the headroom is mis-signed")
        assert v["headroom, points"] >= 0.0

    # The early stratum's headroom must be small, which is what makes barring and bounding equal.
    assert per["stage 0"]["headroom, points"] < 10.0, (
        "if stage 0's headroom grows past ten points, barring and bounding stop being "
        "interchangeable and entry 26's conclusion must be re-derived")

    # And the asymmetry must run the way the harm side already found: least to win where the
    # operation cures most.
    assert per["stage 0"]["headroom, points"] < per["stage II"]["headroom, points"], (
        "the stratum where the operation cures most dogs must have least left for a drug to win")
    assert "DOES NOT REST ON BARRING" in r["verdict"]


def test_no_agent_charges_literally_nothing_without_its_paper_being_read():
    """A harm row registered in the ledger and attached to no agent charges nothing.

    This happened twice on this line: a `bound` field only the validator read, and then an anaemia
    row created in the same session as the kill it belongs beside and never wired to the agent.
    """
    import pathlib as _pl
    import canine_dsp.mammary_catalogue as cat
    import canine_dsp.mammary_closure as _cl

    # THE FIRST VERSION OF THIS TEST PRODUCED A FALSE POSITIVE, and the lesson is worth keeping: it
    # searched one SYNTAX -- membership of an agent's `harms` tuple -- and called everything else an
    # orphan. Two anaesthetic rows are charged through the MORTALITY ledger instead, which is a
    # different and entirely legitimate path. A guard must look for CONSUMERS, not for a shape.
    attached = {h[1] for a in cat.AGENTS for h in a.harms}
    src = _pl.Path(_cl.__file__).parent
    read_elsewhere = set()
    for f in src.glob("mammary_*.py"):
        if f.name == "mammary_inputs.py":
            continue
        body = f.read_text()
        for k in LEDGER._inputs:
            if k.startswith("harm.") and k not in attached and f'"{k}"' in body:
                read_elsewhere.add(k)

    orphans = sorted(k for k in LEDGER._inputs
                     if k.startswith("harm.")
                     and k not in attached
                     and k not in read_elsewhere
                     and k not in _cl.HARM_ROWS_DELIBERATELY_NOT_CHARGED)
    assert not orphans, (
        f"these harm rows are registered, read by nothing and charged to no agent, so they cost "
        f"nothing: {orphans}. Either attach them or list them in "
        f"HARM_ROWS_DELIBERATELY_NOT_CHARGED with the reason.")

    # And the exemption list may not be used to hide a row without a reason.
    for k, why in _cl.HARM_ROWS_DELIBERATELY_NOT_CHARGED.items():
        assert k in LEDGER._inputs, f"{k} is exempted but does not exist"
        assert len(why) > 60, f"{k}'s exemption must state a reason, not a label"


def test_the_delay_has_the_closed_form_and_stalling_cannot_outrun_the_dosing_window():
    """Entry 27: the second scored quantity, delay = L/g + kappa*D.

    Two consequences are asserted because the whole point of the closed form is that they follow
    from it rather than from a simulation: stalling is capped by the dosing window, and the depth
    term is divided by growth.
    """
    for stage in ("stage 0", "stage II", "stage IIIB"):
        r = cl.delay_delivered(stage)
        assert r["stalling is capped at the dosing window"], (
            f"{stage}: kappa <= 1, so kappa*D cannot exceed D; if it does, a kappa is uncapped "
            f"somewhere upstream")
        rebuilt = (r["one-off natural logs"] / r["growth per day"]
                   + sum(r["days bought by stalling, per agent"].values()))
        assert abs(rebuilt - r["days bought in total"]) < 1e-6, (
            "the closed form must be the thing computed, and the stalling term is the sum of "
            "kappa_i * D_i -- NOT the kappa sum times the longest window, which credited firocoxib "
            "with the vaccine's dosing days")
        assert "not a cure" in r["reading"].lower()

    # The per-log value of depth must fall as growth rises -- that is the L/g term.
    slow = cl.delay_delivered("stage I")
    fast = cl.delay_delivered("stage IIIB")
    if slow["one-off natural logs"] > 0 and fast["one-off natural logs"] > 0:
        per_log_slow = slow["days bought by the one-off kill"] / slow["one-off natural logs"]
        per_log_fast = fast["days bought by the one-off kill"] / fast["one-off natural logs"]
        assert per_log_slow > per_log_fast * 5, (
            "a natural log removed should buy many more days in a slow tumour; if it does not, the "
            "per-stratum growth rates have collapsed together")

    # And the TOTAL must still run the usual way. An earlier draft of the note claimed otherwise.
    across = cl.delay_across_the_strata()
    per = across["per stratum"]
    assert per["stage 0"]["days"] < per["stage IIIB"]["days"], (
        "the total delay runs the same way as every other quantity here, because stalling "
        "dominates; the note must not claim this quantity favours the early strata")
    assert "SAME way" in across["verdict"]


def test_the_post_relapse_tail_bites_only_where_the_comparator_is_short():
    """Entry 30: a survival figure includes the months after the cancer has already come back.

    The result worth protecting is that it does NOT cancel uniformly in a ratio: the tail grows with
    the survival, so a short comparator has no room for one and only the treated arm shortens.
    """
    r = cl.what_the_post_relapse_tail_does(tail=0.58)
    per = r["per figure"]

    cox = per["kill.cox2_inhibitor_adjuvant"]
    assert cox["comparator too short to hold a tail"], (
        "63 days from surgery to death cannot contain a disease-free interval plus a post-relapse "
        "course; if this stops being true the asymmetry below disappears")
    assert cox["kappa off relapse"] < cox["kappa as read"] - 0.10, (
        "the COX-2 figure must fall materially: its comparator is short, so the tail does not "
        "cancel and the kill was overstated")

    vaccine = per["kill.vaccine_in_the_bed_adjuvant"]
    assert not vaccine["moves"], (
        "the vaccine's arms are 579 and 788 days, both long enough to hold a tail, so shortening "
        "both by the same fraction must leave the ratio almost untouched -- that cancellation IS "
        "the finding and must not be lost")

    # The null figure may not move on either endpoint, a null being a null.
    assert per["kill.cytotoxic_adjuvant"]["kappa as read"] is None
    assert r["which move"] == ("kill.cox2_inhibitor_adjuvant",)


def test_the_prize_calculation_is_not_biased_by_the_post_relapse_tail():
    """The two most quotable results sit on opposite sides of this correction, so each is tested.

    The prize compares survival PROBABILITIES AT A FIXED HORIZON, not medians. A dog who relapses
    at day 400 and dies of cancer at day 900 is alive at 730 on both curves, and curing her cancer
    leaves her alive at 730 either way -- so the post-relapse months are inside the quantity by
    construction rather than inflating it.
    """
    r = cl.what_competing_mortality_allows("stage 0")
    assert "two years" in str(list(r)), "the quantity must stay anchored to a fixed horizon"
    assert r["alive at two years, cancer-specific"] > r["alive at two years, any cause"], (
        "cancer-specific survival must exceed all-cause at the same horizon; if it does not, the "
        "two curves are not what this calculation assumes and the prize must be re-derived")
    # The headroom is bounded by non-cancer survival, which no cancer treatment can raise.
    assert r["best possible at two years if the cancer were cured outright"] <= (
        r["survival from non-cancer causes alone"] + 1e-9)


def test_the_report_cannot_show_a_raw_kill_sum_beside_a_holding_threshold():
    """Entry 31: the report path and the verdict path answer different questions.

    `the_two_axes` sums each agent's kill at FULL dose with no site access and no weighting by its
    share of the course; `what_the_catalogue_supplies` applies all three. Neither is wrong, but the
    raw sum sits beside a holding threshold of 1.0 in the report, so a reader compares it to 1.0.
    At stage IIIB it is 0.859 against a delivered 0.475 -- 81% high. It must carry both figures.
    """
    for stage in ("stage 0", "stage I", "stage II", "stage IIIA", "stage IIIB"):
        r = cl.the_two_axes(stage=stage)
        assert "delivered, which IS comparable to 1.0" in r, (
            "the report must publish the delivered kill beside the raw sum, or the raw sum reads "
            "as the delivered one")
        assert "UPPER BOUND" in r["what that sum is"], (
            "the raw sum must be labelled an upper bound on the face of the report")
        assert r["sum of it"] >= r["delivered, which IS comparable to 1.0"] - 1e-9, (
            f"at {stage} the raw sum must not fall BELOW the delivered kill; if it does, the two "
            "paths have diverged in the other direction and the labelling is wrong")
        assert r["how far the upper bound sits above it"] >= 0.0

    # The gap is largest where the dose fractions and the course weighting bite hardest, and that
    # is the advanced strata -- the ones the verdict is quoted from.
    wide = cl.the_two_axes(stage="stage IIIB")
    assert wide["how far the upper bound sits above it"] > 0.3, (
        "the stage IIIB gap was 0.384 when found; a much smaller gap means the verdict path has "
        "stopped applying dose or course weighting")


def test_the_tail_fractions_are_declared_figures_and_cannot_carry_a_closure():
    """Entry 32: `tail: float = 0.58` was an undeclared figure, invisible to every guard here.

    Two separate ledger rows, because the mechanism IS that the arms differ -- one number applied to
    both arms asserts the cancellation that is the question. The long arm is second-hand, so it may
    weight or orient and never carry a closure.
    """
    from canine_dsp.mammary_evidence import LEDGER
    import canine_dsp.mammary_inputs  # noqa: F401  (registers the ledger)

    long_arm = LEDGER.get("nh.post_relapse_share_long_arm", "test")
    short_arm = LEDGER.get("nh.post_relapse_share_short_arm", "test")
    assert long_arm.second_hand, (
        "the long-arm fraction reached this line through a relay, not a paper read here; dropping "
        "the flag would let it carry a closure")
    assert long_arm.role not in ("efficacy", "harm"), (
        "a tail fraction is natural history; filing it as efficacy would make the validator refuse "
        "it outright rather than let it weight a sensitivity")
    assert short_arm.central() == 0.0 and not short_arm.second_hand, (
        "the short arm is zero BY CONSTRUCTION -- 63 days cannot hold both intervals -- which is "
        "a derivation, not a borrowed number")

    r = cl.what_the_post_relapse_tail_does()
    assert r["is it applied to the catalogue"] is False
    assert abs(r["tail fraction applied"] - long_arm.central()) < 1e-9, (
        "the function must read the ledger, not a literal; a bare default is what the guards walk "
        "past")

    # The catalogue must still hold the UNCORRECTED figure, or a second-hand number has carried a
    # closure through the back door.
    assert LEDGER.get("kill.cox2_inhibitor_adjuvant", "test").value[1] > 0.85, (
        "the COX-2 kill has been corrected in the catalogue using a second-hand fraction; entry 30 "
        "reports that correction as a sensitivity and may not apply it")


def test_the_prize_is_an_area_and_the_primary_figure_carries_no_competing_risk():
    """Entry 33, rewritten under entry 35's ruling that age is barred from the search.

    THIS TEST PREVIOUSLY ENFORCED THE BARRED REASONING, which is worth recording because it is entry
    31's fault arriving from a RULING rather than from a correction. It asserted that stage IIIB's
    wide two-year gap "must not translate into years" and that a perfect cure stays under ten years
    alive -- the first is the "those dogs die of something else anyway" argument and the second is the
    withdrawn ceiling. A guard pinned to a superseded conclusion defends that conclusion, and a
    ruling supersedes conclusions exactly as a correction does.

    What survives is the method: removing a cause of death does not hand back its share of the deaths
    as years, so a probability gap at one horizon is the wrong quantity for a ten-year bar.
    """
    stages = ("stage 0", "stage I", "stage II", "stage IIIA", "stage IIIB")
    area = {s: cl.the_prize_as_an_area_not_a_gap(s) for s in stages}
    primary = "years the cancer takes (no competing risk) -- THE PRIMARY FIGURE"

    for s in stages:
        assert primary in area[s], (
            "the primary figure must carry no competing-risk term; bounding what a cure is worth by "
            "how long the dog would otherwise live is barred from the search")
        assert area[s][primary] >= area[s]["years a perfect cure buys"] - 1e-9, (
            f"{s}: charging the animal's other mortality can only REDUCE the recoverable years, so "
            "the primary figure must be the larger of the two; if not, the integration is wrong")

    # THE RANKING MUST COME FROM THE AGE-FREE FIGURE. Under the competing-risk reading stage IIIB
    # falls to fourth, and that demotion is the barred argument in numeric form.
    by_primary = sorted(stages, key=lambda s: -area[s][primary])
    assert by_primary[:2] == ["stage IIIA", "stage IIIB"], (
        "the two most advanced strata lose the most life to this cancer and must rank first and "
        "second; if stage IIIB slips, a remaining-life term has re-entered the ranking")
    by_competing = sorted(stages, key=lambda s: -area[s]["years a perfect cure buys"])
    assert by_competing.index("stage IIIB") > by_primary.index("stage IIIB"), (
        "the two readings must still disagree about stage IIIB -- that disagreement IS the reason "
        "the competing-risk figure may not rank strata, and losing it means the test has stopped "
        "demonstrating anything")

    # Stage 0's small prize survives the ruling, for a reason the ruling permits: the OPERATION cured
    # 79.9% of them, which is that stratum's own cancer-specific curve, not an age term.
    assert area["stage 0"][primary] < 2.0 < area["stage I"][primary], (
        "stage 0 must still be much the smallest on the age-free reading; if it is not, the stage "
        "asymmetry was resting on remaining life after all")

    # And the method itself: the area must not collapse back to a one-horizon probability gap.
    assert (area["stage I"]["the vertical gap at two years, for comparison, in points"]
            < area["stage II"]["the vertical gap at two years, for comparison, in points"])
    assert area["stage I"]["years a perfect cure buys"] > area["stage II"]["years a perfect cure buys"]


def test_the_arrest_cap_is_not_what_binds_and_two_strata_cannot_clear_at_any_efficacy():
    """Entry 36. The cap limits each AGENT to the whole growth rate; the SUM has no cap.

    So the ceiling on the sum is the number of agents credited in that stratum, and this line runs at
    2-10% of that ceiling -- "88% of the catalogue is capped" was never the reason nothing closes. The
    agents are weak, not capped. That splits the line into a CATALOGUE problem in the early strata and
    a POTENCY problem in the late ones, which read as one number before this entry.
    """
    req = cl.the_requirement_by_stage()
    cannot, could = [], []
    for stage in ("stage 0", "stage I", "stage II", "stage IIIA", "stage IIIB"):
        axes = cl.the_two_axes(stage=stage)
        n = len(axes["sustained kill, as a multiple of growth (capped at 1.0 by arrest)"])
        ceiling = float(n)                      # every credited agent at its individual cap of 1.0
        delivered = axes["delivered, which IS comparable to 1.0"]
        needed = req[stage]["kappa needed"]

        assert delivered < 0.25 * ceiling, (
            f"{stage}: delivered {delivered:.3f} against a ceiling of {ceiling:.1f}. If this ever "
            "approaches the ceiling the cap becomes the binding constraint and entry 36's split "
            "between a catalogue problem and a potency problem no longer holds")
        (cannot if ceiling < needed else could).append(stage)

    assert cannot == ["stage 0", "stage I"], (
        f"stage 0 and stage I must be the strata that cannot clear at ANY efficacy -- ceilings 2.0 "
        f"and 3.0 against a requirement of 4.312 -- and the set is {cannot}. A change here means "
        "either a kill was rescoped into an early stratum or the requirement moved")
    assert could == ["stage II", "stage IIIA", "stage IIIB"], (
        f"the later strata must remain structurally able to clear, so that their shortfall is a "
        f"potency problem and not a catalogue one; got {could}")
