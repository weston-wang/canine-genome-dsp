"""The citation-subject sweep and the bound-vs-target check."""

from canine_dsp import hsa_citation_audit as ca
from canine_dsp import hsa_conditions as hc
from canine_dsp import hsa_optimize as ho
from canine_dsp import hsa_delivery as hd


def test_no_pointer_resolves_to_an_unrelated_subject():
    f = ca.findings()
    assert f["pointers_resolving_to_an_unrelated_subject"] == 0
    assert f["resolved_and_subject_checked_this_pass"] + \
        f["checked_at_source_in_an_earlier_pass"] == f["pmids_on_this_line"]


def test_the_one_mismatch_is_a_class_not_a_subject_error():
    d = ca.THE_SCHEDULE_LEVER_CITES_A_CLASS_THIS_MODULE_EXCLUDED
    assert "BET BROMODOMAIN" in d["the_mismatch"]
    assert "DEMETHYLASE" in d["the_mismatch"]
    # the citations themselves must stay graded as correct
    assert "Nothing is misquoted" in d["the_citations_are_correct_and_on_topic"]
    assert d["effect_on_the_verdict"].startswith("NONE")


def test_the_mechanism_claim_is_withdrawn_from_the_lever_itself():
    lever = hc.LEVERS_ON_THE_MARROW_BUDGET[0]
    text = " ".join(str(v) for v in lever.values())
    assert "mechanism_claim_WITHDRAWN_2026_12_31" in lever
    # the withdrawn sentence may only appear as a withdrawal, never as a live reason
    assert "real biological reset and not an accounting one" not in lever["why_it_is_a_real_lever"]
    assert "34023294" in text and "32599615" in text


def test_withdrawing_the_mechanism_does_not_move_the_numbers():
    buys = hc.what_the_levers_buy()
    # restated after the kill prior was re-centred onto its own bound the same day;
    # before that they were 0.9929 / 0.9877 / 0.9952. The LEVER is still worth
    # about a point either way, which is the claim this test exists to hold.
    assert buys["as_recorded_continuous_budget_0_33"] == 0.9636
    assert buys["intermittent_kill_strictly_dose_x_time"] == 0.9527
    assert buys["intermittent_effect_persists_through_the_gap"] == 0.9675


def test_every_bound_states_what_it_bounds_and_which_way_it_pushes():
    for b in ca.BOUND_AUDIT:
        assert b["what_it_bounds"] and b["direction"] and b["status"]


def test_no_bound_is_load_bearing_in_the_favourable_direction():
    assert ca.findings()["bounds_used_in_the_favourable_direction_and_load_bearing"] == 0


def test_the_mortality_bound_really_does_exceed_the_cap_it_is_never_compared_with():
    bound = ho.mortality()["upper_bound_on_treatment_death"]
    assert bound == 0.0933
    assert bound > hd.MORTALITY_CAP
    assert round(bound / hd.MORTALITY_CAP, 2) == 1.87


def test_the_bound_excludes_the_two_agents_that_carry_the_corner():
    m = ho.mortality()
    assert len(m["components_with_canine_exposure"]) == 2
    assert "no canine exposure" in m["not_counted"]


def test_the_repair_is_named_but_not_made_silently():
    r = ca.MORTALITY_BOUND_IS_NEVER_PUT_AGAINST_ITS_CAP
    assert r["is_this_an_open_gap"].startswith("NO")
    assert "NOT done silently" in r["the_right_repair"]


def test_no_module_attributes_the_systematic_review_to_the_wrong_author():
    """A correction recorded in a status document is not a correction applied."""
    import pathlib
    for f in pathlib.Path("src/canine_dsp").glob("hsa_*.py"):
        text = f.read_text()
        for line in text.split("\n"):
            if "36322487" in line and "Ruffoni" in line:
                assert "Schick" in line, f"{f.name}: {line.strip()[:90]}"


def test_the_uncited_figure_sweep_is_recorded_with_its_one_defect():
    from canine_dsp import hsa_citation_audit as ca
    r = ca.UNCITED_FIGURE_SWEEP
    assert r["result"].startswith("NO FIGURE ON THIS LINE IS CARRIED AS A MEASUREMENT")
    assert "40334697" in r["the_one_real_defect_and_it_is_an_attribution"]
    assert r["load_bearing"].startswith("no")


# =============================================================================================
# THE PAIRING GUARD (2026-12-31). A subject sweep asks whether a pointer is ON TOPIC; it cannot
# see a pointer that is on topic and still not the source of the claim beside it. And a sweep
# cannot cover a record written after it ran, which is how this one got through.
# =============================================================================================

import pathlib
import re

from canine_dsp import hsa_citation_audit as audit

SRC = pathlib.Path(audit.__file__).resolve().parent
WINDOW = 1200  # characters either side: roughly one record, so the pointer must sit in it
# The audit module is the registry itself: it names each figure beside the pointer it pins
# it to, and its prose quotes the wrong pointer on purpose.
REGISTRY = "hsa_citation_audit.py"


def _offences(figures: dict[str, str], root: pathlib.Path) -> list[str]:
    out = []
    for path in sorted(root.glob("hsa_*.py")):
        if path.name == REGISTRY:
            continue
        text = path.read_text()
        for figure, pmid in figures.items():
            for m in re.finditer(re.escape(figure), text):
                near = text[max(0, m.start() - WINDOW):m.end() + WINDOW]
                if pmid in near:
                    continue
                line = text[:m.start()].count("\n") + 1
                out.append(f"{path.name}:{line}: '{figure}' without PMID {pmid} in the same record")
    return out


def test_every_travelling_figure_names_the_paper_that_reports_it():
    offences = _offences(audit.FIGURE_TO_ITS_SOURCE, SRC)
    assert not offences, (
        "a figure appears without the pointer to the paper reporting it, or beside a different "
        "pointer. That is a right-number-wrong-pointer, which a subject check cannot catch "
        "because the other pointer is usually on topic too.\n" + "\n".join(offences)
    )


def test_the_guard_catches_the_pointer_that_was_actually_wrong(tmp_path):
    """The CNS row carried the count and the multifocality claim under the review's PMID alone."""
    fake = tmp_path / "hsa_fake.py"
    fake.write_text('X = "the largest source of secondary brain tumours, 51 of 177; '
                    'invariably multifocal (PMID 33302811)."\n')
    assert _offences({"51 of 177": "18289306"}, tmp_path)
    fake.write_text('X = "51 of 177 (29%) at post-mortem, Snyder 2008 (PMID 18289306)."\n')
    assert not _offences({"51 of 177": "18289306"}, tmp_path)


def test_the_record_says_why_the_sweep_passed_it_not_only_that_it_was_wrong():
    rec = audit.THE_SUBJECT_SWEEP_COULD_NOT_SEE_THIS
    why = rec["why_the_sweep_passed_it"]
    assert "SUBJECT QUESTION" in why and "DID NOT EXIST WHEN THE SWEEP RAN" in why
    assert "33302811" in rec["what_was_wrong"] and "18289306" in rec["what_was_wrong"]
    assert "no number moves" in rec["what_was_NOT_wrong"]
