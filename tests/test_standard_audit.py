"""Grading must be against the user's stated bar, not against "has it been demonstrated in a dog"."""

from canine_dsp import standard_audit as sa


def test_the_growth_bar_is_conservative_not_flattering():
    """The one input that genuinely failed. Its derivation has to show the bar is HARDER than the
    clinical data requires -- a conservative bar cannot manufacture a closure."""
    d = sa.growth_bar_derivation()
    assert d["bar_is_conservative"] is True
    assert d["bar_in_use"] > d["implied_range"][1]
    assert min(d["conservatism_factor"]) > 1.0


def test_the_conclusion_survives_the_plausible_growth_range():
    """If the answer only works at one growth value it is an artefact of that value."""
    s = sa.growth_sensitivity()
    assert len(s) == 3
    for row in s.values():
        # the synthetic-lethal agent must stay far below full systemic exposure at every rate
        # corrected 2026-12-30: 20 nM over 7 days (TNG456), was 10 nM over 3 days. Still small
        # against the placeholder exposure, which is itself ungraded as a closure input.
        assert row["tng908"]["min_access_fraction"] < 0.02


def test_no_input_fails_for_lack_of_a_canine_measurement_alone():
    """Rule 2: 'unmeasured in the dog' is not a gap under the stated bar. Any failing input must
    fail for having NO basis or a circular one -- never merely for lacking a canine measurement."""
    for g in sa.failing():
        assert g.verdict in (sa.Verdict.FAILS_NO_BASIS, sa.Verdict.FAILS_CIRCULAR,
                             sa.Verdict.FLAGGED_UNCITED)
        why = g.why.lower()
        assert "no basis" in why or "circular" in why or "point prior" in why \
            or "no derivation" in why or "no citation" in why or "contradicted by the record" in why


def test_items_wrongly_called_gaps_are_recorded_as_such():
    """The rule-2 error itself has to be in the record, or it recurs."""
    wrong = sa.wrongly_reported_as_gaps()
    assert len(wrong) >= 4
    for g in wrong:
        assert g.verdict is sa.Verdict.PASSES


def test_statement_reports_both_counts():
    s = sa.statement()
    assert "PASS" in s
    assert "wrongly reported" in s.lower() or "Wrongly reported" in s


def test_the_audit_fails_what_the_reference_check_could_not_back():
    """The audit said failing() == [] while the induction agent's exposure was misread from its own
    source and five families of constants had no citation. It must fail those, by name."""
    failing = {g.name: g.verdict for g in sa.failing()}
    assert failing["RGN3067 unbound exposure in brain (induction agent)"] is sa.Verdict.FAILS_CIRCULAR
    assert failing["generic small-molecule brain access (0.021 parenchyma)"] is sa.Verdict.FAILS_CIRCULAR
    uncited = {g.name for g in sa.uncited_constants()}
    assert {"paxalisib per-day kill potency", "toxicity budgets",
            "catalogue kill potencies (15 agents, 0.06-0.30/day)",
            "duty fractions (0.80 / 0.30) and cycling fraction (0.20)",
            "access figures for liposomes, antibodies, cells and CSF",
            "Monte Carlo spread parameters"} == uncited
    assert len(failing) == 8


def test_uncited_constants_are_flagged_not_replaced():
    """Flagging must not invent a value: the constants stay exactly as the model had them."""
    from canine_dsp.core import catalogue as cat, dormancy, microtubule_route as mr

    assert mr.REFERENCE_DUTY == 0.80 and mr.PAXALISIB_POTENCY == 0.15
    assert dormancy.CYCLING_FRACTION_DEFAULT == 0.20
    assert cat.SMALL_MOLECULE_ACCESS[cat.PARENCHYMA] == 0.021


def test_no_live_scenario_uses_an_assumed_parameter():
    """The fallbacks may remain in code, but no tier/site combination in the grid may reach them."""
    from canine_dsp import emergence as em, maintenance_durability as md
    from canine_dsp.core.evidence import Provenance

    for tier in md.TIERS:
        assert tier.pkpd_key is not None, tier.genotype
        for site in md.SITES:
            p = em.reach_fail_param(site.name, tier.pkpd_key)
            assert p.provenance is not Provenance.ASSUMED, (tier.genotype, site.name)
        assert em.reroute_param(tier.lock.name).provenance is not Provenance.ASSUMED
