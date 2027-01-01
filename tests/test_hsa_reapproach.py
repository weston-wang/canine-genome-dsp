import numpy as np

from canine_dsp import hsa_horizon as H
from canine_dsp import hsa_reapproach as R


def test_new_simulate_arguments_change_nothing_by_default():
    a = H.simulate(H.RECOMMENDED, n=600, seed=3)["_cleared"]
    b = H.simulate(H.RECOMMENDED, n=600, seed=3, birth_rate=None, pulses=(), immune_scale=None)["_cleared"]
    assert (a == b).all()


def test_the_kill_set_is_the_programmes_own_set():
    assert R.the_kill_set_is_the_programmes_own_set()["same"]
    zero = [k for k, v in R.MODALITIES.items() if v.startswith(("ZERO", "NOT"))]
    assert all("ON PURPOSE" in R.MODALITIES[k] or "Assessed" in R.MODALITIES[k] for k in zero)


def test_every_window_says_what_ends_it():
    for w, rec in R.WHAT_ENDS_EACH_WINDOW.items():
        assert rec["ended_by"] and isinstance(rec["bounds_the_drug_in_the_dog"], bool), w
    assert not R.WHAT_ENDS_EACH_WINDOW["macrophage activator, 72 weeks"]["bounds_the_drug_in_the_dog"]


def test_the_activator_ceiling_moves_with_the_denominator_and_is_restored():
    before = H.LOADS[("macrophage activator", "inflammation")]
    c = R.activator_ceiling()
    assert H.LOADS[("macrophage activator", "inflammation")] == before
    assert c[104]["as consumed (204 x 200)"] > c[104]["source's own course (204 x 252)"]
    assert c[140]["source's own course (204 x 252)"] <= c["limit"] < c[140]["as consumed (204 x 200)"]


def test_the_slow_stratum_is_open_only_under_full_growth_scaling():
    s = R.scaling(n=3000, weeks=(72,))[72]
    assert s[1.0]["slow"] < 0.05 and s[1.0]["fast"] > 0.98
    assert s[0.5]["slow"] > 0.95 and s[0.5]["fast"] > 0.98
    assert s[0.0]["fast"] > 0.98            # the fast stratum does not reopen


def test_recorded_programme_is_not_changed_by_this_module():
    assert H.RECOMMENDED.activator_weeks == 72


def test_forward_radioligand_is_a_prior_not_a_closure():
    a = R.alpha_radioligand(n=50_000)
    assert 0.2 < a["share_of_prior_closing_the_band"] < 0.7
    assert a["share_of_prior_closing_the_slow_stratum"] < a["share_of_prior_closing_the_band"]


def test_the_36_weeks_is_a_protocol_duration_and_the_course_is_swept():
    assert "PROTOCOL" in R.WHAT_ENDS_THE_36_WEEKS["category"]
    assert R.WHAT_ENDS_THE_36_WEEKS["is_it_the_agents_own_mechanism"].startswith("YES")
    t = np.ones((len(R.WEEKS), len(R.PHIS), 3)); t[:, -1, 0] = 0.0
    j = R.joint_sweep(t, n=20_000)
    assert j["band"]["share_of_joint_prior_where_every_dog_clears"] == 1.0
    assert j["slow"]["share_of_joint_prior_where_every_dog_clears"] < 1.0
    assert "NOT decided" in j["what_the_window_decides"]["brain deposit"]


def test_the_anthracycline_block_counts_toward_no_closure():
    d = R.anthracycline_block_depth(n=5000)
    assert d["logs_removed_over_the_block_median"] < 0
    assert "no closure" in d["grade"]


# ---- 2027-01-01: derived scaling, anthracycline record, brain row --------------------------------
def test_phi_prior_is_derived_and_puts_full_growth_tying_in_the_corner():
    phi = R.phi_prior(100_000)
    assert 0.0 <= phi.min() and phi.max() <= 1.0
    # WHY: phi = 1 needs both factors fully growth-tied at once, so mass near 1 must be thin
    assert (phi > 0.9).mean() < 0.03 < (phi < 0.6).mean()
    assert R.phi_prior(100_000, cell="macrophage").max() <= 0.75


def test_anthracycline_removes_no_cells_but_is_not_recorded_as_inert():
    d = R.anthracycline_block_depth(4000)
    assert d["logs_removed_over_the_block_median"] < 0          # why it closes nothing alone
    rec = R.ANTHRACYCLINE_RECORD
    assert rec["cells_it_removes"] == 0 and rec["rows_it_closes_alone"] == 0
    assert "CHARGED" in rec["harm"]
    cf = R.anthracycline_counterfactual(2000)
    moved = {k for k in cf["as_recorded"]
             if abs(cf["as_recorded"][k] - cf["block_does_nothing"][k]) > 0.05}
    assert moved == set(rec["rows_its_slowing_moves"])          # exactly the band, nothing else


def test_whole_brain_harm_is_charged_per_fraction():
    h = R.wbrt_harm(20_000)
    five, ten = h["25 Gy in 5"], h["25 Gy in 10 (the human preventive course)"]
    assert ten["anaesthetic_death_median"] > 1.8 * five["anaesthetic_death_median"]
    assert h["30 Gy in 5"]["late_brain_injury_median"] > five["late_brain_injury_median"]
    assert all(v["inside_the_one_in_three_gate"] for v in h.values())


def test_radiation_cannot_close_the_brain_row_at_any_fractionation():
    c = R.radiation_fractionation_ceiling()
    assert max(c["logs_at_the_brain_ceiling"].values()) <= c["limit_no_scheme_can_pass"]
    assert c["limit_no_scheme_can_pass"] < c["needed_for_the_whole_occult_range"]


def test_brain_row_open_because_not_deep_enough_and_a_T_cell_cannot_help_where_it_cannot_read():
    args = dict(gref=0.0923, m=1.3, v=0.5, wbrt_logs=2.9)
    for g in (0.0287, 0.0505, 0.102):
        # a deposit a T cell cannot read gets nothing from phi or from the vaccine at reach 0
        lims = {R._deposit_limit(g, phi=p, r=0.0, visible=0, **args) for p in (0.0, 0.5, 1.0)}
        assert len(lims) == 1 and lims.pop() < R.OCCULT_CEILING_CELLS
    # the one exception is the slow, readable deposit at a fixed daily kill
    assert R._deposit_limit(0.0287, phi=0.0, r=0.0, visible=1, **args) >= R.OCCULT_CEILING_CELLS
    assert R._deposit_limit(0.102, phi=0.0, r=0.0, visible=1, **args) < R.OCCULT_CEILING_CELLS
    assert "NOT DEEP ENOUGH" in R.BRAIN_VERDICT["reason_open"]
    assert set(R.BRAIN_AXES["languages_searched"]) >= {"English", "Japanese", "Chinese", "Korean"}


# ---- 2027-01-01, second pass: operations as options, brain shortfall ------------------------------
def test_a_slowing_is_never_recorded_as_a_closure():
    rec = R.ANTHRACYCLINE_RECORD
    assert rec["contributes_to_closure"] == 0 and "earns nothing" in rec["in_the_terms_of_the_bar"]
    w = R.anthracycline_what_the_partners_meet(2000)
    assert all(w[k]["logs_smaller_at_day_112"] > 0 for k in ("slow", "band", "fast"))
    # WHY arginine depletion adds no depth where nothing else kills: its whole prior is below growth
    assert "strictly below 1" in R.ARGININE["with_an_autophagy_or_uptake_blocker"]
    assert R._deposit_limit(0.05, 0.0923, 1.0, 0.0, 0, 1.3, 0.5, 2.86, extra_k=0.99,
                            extra_days=840.0) < 10 ** 2.86


def test_operations_are_scored_as_options_not_assumed():
    o = R.operations_as_options(2000)
    t = o["what_the_spleen_operation_buys_in_the_tumour_arithmetic"]
    # the operation is kept for the bleeding, not for depth: no stratum's tumour verdict moves
    assert all(abs(t["spleen out"][k] - t["spleen left in"][k]) < 0.05 for k in t["spleen out"])
    u = o["unruptured"]
    assert u["operative_death"] < u["death_from_a_later_rupture_if_left_in_median"]
    assert o["heart_sac_operation"]["fast stratum"].startswith("DROP")
    assert o["heart_sac_operation"]["band and slow strata"].startswith("KEEP")


def test_the_deposit_ceiling_is_a_bound_with_the_mass_below_it():
    d = R.deposit_size_prior()
    vals = list(d.values())
    assert vals == sorted(vals) and vals[0] > 0.9 and vals[-1] == 1.0
    assert "closes nothing" in R.DEPOSIT_PRIOR["what_it_is"]          # it stays a named stratum


def test_forward_brain_levers_never_enter_the_in_hand_count():
    b = R.brain_shortfall(2000)
    assert set(b) >= {"in_hand", "forward"}
    for k in ("slow", "band", "fast"):
        assert b["forward"][k]["radiation + sensitiser, closed up to cells (median)"] > \
            b["in_hand"][k]["closed_for_a_largest_deposit_up_to_cells"] < R.OCCULT_CEILING_CELLS
    assert "ABSTRACTS ONLY" in R.RADIOSENSITISER["read"]
    assert R.radiosensitiser_depth(20_000)["share_of_prior_reaching_6_logs"] < 0.5


# ---- 2027-01-01, third pass: sensitiser from the papers, operation record -------------------------
def test_the_sensitiser_closes_only_the_stratum_its_own_papers_support():
    s = R.sensitiser_from_the_papers(50_000)
    lost, intact = s["repair-kinase inhibitor / p53 lost"], s["repair-kinase inhibitor / p53 intact"]
    assert lost["share_of_prior_reaching_6_logs"] > 0.8          # the stratum the papers select
    assert intact["share_of_prior_reaching_6_logs"] == 0.0       # exactly this one stays open
    assert s["demethylase inhibitor / either"]["share_of_prior_reaching_6_logs"] == 0.0
    assert 0 < s["harm_of_the_sensitised_course"]["share_of_prior_inside_the_one_in_three_gate"] < 1
    read = R.SENSITISER_READ["what_was_read"]
    assert len(read) == 4 and any("NOT the in-vivo" in v for v in read.values())
    assert "not_used" in R.SENSITISER_READ["demethylase_inhibitor"]   # a delay licenses no depth


def test_spleen_removal_closes_no_route_and_the_drain_is_charged():
    o = R.OPERATION_RECORD
    assert o["spleen removal"]["route_it_closes"].startswith("NONE")
    assert "BLEEDING" in o["spleen removal"]["why_it_is_kept"]
    h = o["heart mass, fast stratum"]
    assert "KILL" in h["the_credit"] and "CHARGED" in h["the_drain_on_day_0"]
    assert "NOT site-resolved" in h["what_that_credit_assumes"]
    assert len(R.SUBTRACTING_AGENTS["rows_it_leaves_weakest"]) == 3


# ---- 2027-01-01, fourth pass: p53 as a prior, the intact search, harm by organ --------------------
def test_p53_is_a_prior_with_both_ends_and_never_a_gate():
    c = R.P53_CONDITIONING
    assert c["observable"].startswith("NOT") and "NO row is gated" in c["so"]
    assert "35867969" in c["share_of_tumours_carrying_the_loss"]
    assert "32210430" in c["share_of_tumours_carrying_the_loss"]
    p = R.p53_prior(50_000)
    assert 0.1 < p["p5_p95"][0] < p["prior_that_the_brain_deposit_is_p53_lost_median"] < p["p5_p95"][1] < 0.66
    assert "CLOSED" in p["verdict_if_lost"] and "OPEN" in p["verdict_if_intact"]


def test_the_p53_intact_group_is_open_because_not_deep_enough():
    d = R.p53_intact_depth(50_000)
    assert all(v["share_of_prior_reaching_6_logs"] < 0.05 for v in d.values())
    assert d["both sensitisers"]["logs_median"] >= d["demethylase inhibitor"]["logs_median"] > 2.86
    assert R.P53_INTACT_SEARCH["verdict"].startswith("REACHABLE BUT NOT DEEP ENOUGH")
    assert "ZERO" in R.P53_INTACT_SEARCH["candidates"]["senolytic after radiation"]


def test_the_sensitiser_raises_the_brain_charge_and_gut_is_the_binding_organ():
    h = R.sensitised_harm(50_000)
    # WHY: a sensitiser raises exactly the late-brain term; it may not sit at the plain figure
    assert h["brain (late injury), sensitised"]["median"] > h["brain (late injury), plain radiation"]["median"] > 0
    assert h["gut and mouth lining (class at MTD)"]["share_of_prior_inside_the_gate"] < 1.0
    assert "CLASS AT THE MAXIMUM TOLERATED DOSE" in R.SENSITISED_HARM["gut and mouth lining"]


# ---- 2027-01-01: a name that matches nothing must fail loudly -------------------------------------
def test_unknown_names_raise_in_the_harm_ledger_and_the_mortality_ledger():
    import dataclasses
    import pytest
    from canine_dsp import hsa_net_survival as N

    class Misspelt(H.Schedule):
        def days(self):
            d = dict(super().days())
            d["activater"] = d.pop(next(iter(d)))
            return d
    bad = Misspelt(**dataclasses.asdict(H.RECOMMENDED))
    with pytest.raises(KeyError):
        H.cumulative_toxicity(bad, n=100)
    with pytest.raises(KeyError):
        N.treatment_mortality(programme=("splenectomy for a ruptured spleen",), n=100)
    with pytest.raises(KeyError):
        N.treatment_mortality(episodes={"no such procedure": 3}, n=100)
    # and the real names still go through
    assert H.cumulative_toxicity(H.RECOMMENDED, n=500)
    assert N.treatment_mortality(n=500)["median"] > 0
    assert {a for a, _ in H.LOADS} - set(H.RECOMMENDED.days()) - {"eBAT", "doxorubicin", "lomustine"} \
        == set(H.LEDGER_AGENTS_NO_SCHEDULE_CAN_GIVE)
