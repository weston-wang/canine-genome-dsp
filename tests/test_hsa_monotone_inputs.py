"""The monotone-input census: the durable form of the against-the-programme rule."""

from canine_dsp import hsa_monotone_inputs as M


def test_every_censused_input_states_its_no_effect_point():
    for row in M.INPUT_CENSUS:
        assert row["no_effect_at"], row["input"]
        assert isinstance(row["crosses_no_effect"], bool)
        assert row["verdict"]


def test_the_census_covers_every_live_prior_of_the_simulation():
    """If hsa_horizon.draw gains a parameter, this census has to gain a row."""
    import inspect

    from canine_dsp import hsa_horizon as H

    src = inspect.getsource(H.draw)
    assigned = {line.split('p["')[1].split('"]')[0]
                for line in src.splitlines() if 'p["' in line and "=" in line.split('p["')[0] + "="}
    assigned = {k for k in assigned if k not in ("days", "log_death", "log_left", "g")}
    censused = set()
    for row in M.INPUT_CENSUS:
        if 'p["' in row["input"]:
            censused.add(row["input"].split('p["')[1].split('"]')[0])
    missing = assigned - censused - {"m0"}
    assert not missing, f"uncensused live priors: {sorted(missing)}"


def test_the_one_unrecorded_monotone_input_is_named():
    """3 -> 4 monotone favourable, 2026-12-31: p["attribution"] was added later the same night and
    this module's own guard caught it as an uncensused live prior.

    It is now the LARGEST monotone-favourable input on the line, and the only one whose default sits
    at the generous end of its own range. The lever is still the only monotone input whose basis
    lives outside the module that draws it, which is what this assertion is about.

    4 -> 5 on 2027-01-01, the same way: this module's guard reported p["immune_competence"] as an
    uncensused live prior. It entered when the patient was fixed to a non-large neutered breed and
    no pass had graded it since. It is monotone favourable and its support does not reach the
    no-effect point, so it is favourable BY THE PATIENT DEFINITION rather than by an assumption --
    which is why it is censused and named rather than swept.
    """
    a = M.audit()
    assert a["monotone_and_unrecorded_in_its_own_module"] == ['hsa_horizon.draw p["lever"]']
    assert a["monotone_favourable"] == 5
    assert a["monotone_unfavourable"] == 1


def test_the_attribution_is_censused_as_the_largest_monotone_favourable_input():
    row = [r for r in M.INPUT_CENSUS if "attribution" in r["input"]][0]
    assert row["crosses_no_effect"] is False
    assert "LARGEST monotone-favourable" in row["direction_on_the_verdict"]
    assert "0.656 -> 0.139" in row["direction_on_the_verdict"]
    # and the conjunction is checked at the pessimistic end, which is why it does not decide a route
    assert "+0.4984" in row["verdict"]


def test_the_rule_is_stated_as_monotonicity_not_as_direction():
    assert "MONOTONE" in M.THE_RULE["the_durable_form"]
    assert "Direction is incidental" in M.THE_RULE["the_durable_form"]
    assert "no-effect" in M.THE_RULE["the_operational_test"]


def test_the_delay_to_rate_conversion_reproduces_the_stated_range():
    c = M.conversion_arithmetic()
    assert c["reproduces"] is True
    assert c["rounded_range"] == (0.52, 0.66)
    assert "1 - 1/R" in c["form_used"]



def test_the_monotone_multiplier_is_worth_under_a_point():
    s = M.lever_sensitivity(n=4000)
    assert s["spread"] < 0.05
    assert s["lever_removed_entirely"] <= s["as_consumed_windowed_to_the_checkpoint"]
    assert s["applied_over_the_whole_vaccine_course"] >= s["as_consumed_windowed_to_the_checkpoint"]


def test_monotone_filters_both_ways():
    assert all(not r["crosses_no_effect"] for r in M.monotone())
    assert all(r["direction_on_the_verdict"].startswith("favourable") for r in M.monotone(True))
    assert all(r["direction_on_the_verdict"].startswith("UNFAVOURABLE") for r in M.monotone(False))
