"""The audit that answers "is it covered" by running rather than by remembering."""
from canine_dsp import blood_standard_audit as SA
from canine_dsp.blood_ledger import LEDGER


def test_what_is_open_is_exactly_what_failing_returns():
    """Rule 11 in one assertion. Any coverage question is answered by this list and no other."""
    v = SA.the_verdict()
    assert v["what is open"] == tuple(i.key for i in SA.failing())
    assert set(v["what is open"]).isdisjoint(v["what may not be called open"])


def test_every_failing_item_names_a_code_path_rather_than_an_absence():
    """A gap is a number with NO basis, or one whose basis is circular, tuned or CONTRADICTED.
    'Never measured in this disease' is neither, so every failing item must say which code path
    would have to change -- which is also the test that stops an absence being filed as a gap."""
    for item in SA.failing():
        assert item.code_path and "." in item.code_path
        assert item.grade == "FAILS"
        low = item.why.lower()
        assert ("contradicted" in low or "thin" in low or "no basis" in low
                or "circular" in low or "tuned" in low), (
            f"{item.key} is listed as failing without naming which of the two failure kinds it is")


def test_no_closed_item_is_phrased_as_an_absence():
    """The softened re-grades this project has recorded: 'has never been measured in this tumour',
    'rests on an unmeasured combination', 'is a requirement derived from the model rather than an
    effect size'. Each closed item must carry a positive grade and say what stands behind it."""
    for item in SA.wrongly_reported_as_gaps():
        assert item.grade in {"DERIVED", "TRANSFERRED", "CLASS ASSUMPTION", "MEASURED",
                              "CONVENTION"}
        assert item.code_path
        assert len(item.why) > 200, f"{item.key} closes on an assertion rather than an argument"


def test_the_verdict_is_a_conjunction_and_never_odds():
    """Rule 12. The headline is every programme's CLOSED/OPEN state plus the finite list of
    conditions, not a probability -- enumerating the failure modes is what makes it decidable."""
    v = SA.the_verdict()
    assert "not odds" in v
    for row in v["programmes"]:
        assert isinstance(row["clears the body by killing"], bool)
        assert isinstance(row["survivable (ahead of standard care at EVERY horizon)"], bool)


def test_a_caveat_is_graded_by_recomputation_and_not_by_its_label():
    """The right question is not 'is the caveat recorded' but 'does it change a number'. Proved by
    moving each input to its centre and re-reading every verdict number; a label that is honest and
    unwired passes any audit that only checks for labels."""
    rows = SA.caveat_consumption()
    assert any(r["CHANGES A VERDICT NUMBER"] for r in rows), "no caveat is load-bearing at all"
    assert any(not r["CHANGES A VERDICT NUMBER"] for r in rows), (
        "every caveat load-bearing means the probe is not discriminating")
    for r in rows:
        if r["CHANGES A VERDICT NUMBER"]:
            assert r["verdict numbers as they stand"] != r[
                "verdict numbers with this input at its centre"]


def test_the_enzymes_inertness_is_the_evidence_for_the_open_item():
    """The loop closes: the measured increment reads as inert because it is NOT YET WIRED INTO THE
    CATALOGUE, which is precisely what failing() reports. If someone wires it, this test fails and
    the open item must be re-graded in the same change."""
    inert = {c["key"] for c in SA.the_inert_caveats()}
    assert "increment_from_the_enzyme_over_the_backbone" in inert
    assert any("asparagine-depleting enzyme" in i.key for i in SA.failing())


def test_the_arrest_figure_is_inert_by_design_and_says_so():
    """The other inert caveat is inert on purpose: an unsigned prior read at its floor of zero."""
    inert = {c["key"] for c in SA.the_inert_caveats()}
    assert "arrest_share_of_growth_kinase_inhibitor" in inert
    assert LEDGER.for_a_verdict("arrest_share_of_growth_kinase_inhibitor") == 0.0
