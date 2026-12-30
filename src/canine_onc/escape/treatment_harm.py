"""Report 479: what the cure costs, computed rather than asserted.

Every arm in this package is priced for what it KILLS -- ``Arm.kill_per_day``, retention
factors, resistance flags -- and charged nothing for what it COSTS. Report 471 noticed the
universe had no route for the programme killing the patient and decided that route for all
twenty-two rows, but against ONE intervention each: the adoptive-transfer arm, or the
allogeneic graft. It charged nothing for the other arms, and nothing at all for arms
COMPOSING. Closing ten routes takes something like ten arms, and ten arms share the dog's
organs.

This module is the composition. It is a model, not a lookup, and it is the standard one:
the logistic form of the normal-tissue complication probability (NTCP) curve used in
radiation oncology, which exists precisely to answer "how much insult before this organ
fails". Nothing here is novel; that is the point. A novel toxicity model would be the least
credible object in the repository.

THE MODEL
---------
Each organ system *j* carries a tolerance. A modality *a* consumes a fraction ``u[a][j]`` of
it. Burdens on one organ ADD, because they draw on one reserve::

    U[j] = sum over a of u[a][j]

and the chance that organ shows grade >= 3 toxicity saturates in that total::

    p[j] = 1 / (1 + (1 / U[j]) ** k),   k = 4 * STEEPNESS_GAMMA_50

so that ``p = 0.5`` exactly at ``U = 1``, which is the definition of tolerance. Grade >= 3
toxicity is not death, so each organ carries a case fatality, and the programme's
treatment-caused mortality is the complement of surviving every organ::

    m = 1 - product over j of (1 - p[j] * ORGAN_CASE_FATALITY[j])

Organs are composed as independent because they fail by different mechanisms; that is an
assumption, stated here, and it is conservative in the direction that matters (dependence
would raise *m*, not lower it).

WHERE THE NUMBERS COME FROM, AND WHY THEY ARE NOT INVENTED
----------------------------------------------------------
``u[a][j]`` is never authored. It is DERIVED by inverting the curve on a published canine
grade >= 3 toxicity rate for that modality given alone::

    u = (p / (1 - p)) ** (1 / k)

so a modality observed to cause grade >= 3 neutropenia in 25% of dogs consumes whatever
fraction of marrow tolerance reproduces 25%, and no more. The measured input is the canine
AE rate; the fraction is arithmetic on it. :func:`tolerance_consumed_by_observed_rate` is
that inversion and it is the only way a burden enters this module.

An organ with no published canine rate for a modality gets NO burden and the modality is
marked incomplete, so a composition that includes it returns ``None`` for mortality rather
than a number that reads as knowledge. "Harm undetermined" is a real answer here.

WHAT IT CANNOT DO
-----------------
It cannot tell you a dog's risk. ``p[j]`` is a cohort frequency reproduced from published
series, so the output is a statement about programmes, not patients. It does not model time:
an agent given for six months and one given once consume tolerance identically here, which
understates chronic exposure. It knows nothing of supportive care, which is exactly what
``ORGAN_CASE_FATALITY`` is standing in for, crudely. And the steepness is a parameter, not a
measurement -- :func:`steepness_sensitivity` exists so that no verdict rests on its value
without that being visible.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

__all__ = [
    "ORGAN_CASE_FATALITY",
    "STEEPNESS_GAMMA_50",
    "ModalityToxicity",
    "Organ",
    "break_even_tail",
    "complication_probability",
    "compose_harm",
    "steepness_sensitivity",
    "tolerance_consumed_by_observed_rate",
]


class Organ(str, Enum):
    """The systems through which canine cancer treatment actually kills."""

    MARROW = "marrow"
    GUT = "gut"
    HEART = "heart"
    KIDNEY = "kidney"
    BLADDER = "bladder wall"
    LIVER = "liver"
    LUNG = "lung"
    NEURO = "nervous system"
    IMMUNE = "immune competence"
    PROCEDURAL = "procedure itself"


#: Steepness of the NTCP curve at tolerance. Published human NTCP fits put gamma_50 between
#: about 1 and 4 depending on organ and endpoint; 1.0 is the shallow end, chosen because a
#: steep curve manufactures certainty from modest observed rates. It is a PARAMETER: every
#: verdict that depends on it must be re-run through steepness_sensitivity, which is why that
#: function exists and why the per-route decision calls it.
STEEPNESS_GAMMA_50: float = 1.0

#: Probability that grade >= 3 toxicity of an organ kills the dog, given the supportive care
#: a referral practice provides. These are the crudest numbers in the module and they are
#: deliberately coarse: they stand in for all of supportive care. They are ASSUMED, labelled
#: as such wherever a verdict uses them, and the sensitivity function moves them too.
ORGAN_CASE_FATALITY: dict[Organ, float] = {
    Organ.MARROW: 0.04,
    Organ.GUT: 0.03,
    Organ.HEART: 0.35,
    Organ.KIDNEY: 0.25,
    # Sterile haemorrhagic cystitis is the case that set this. It is miserable and it is
    # dose-limiting, but it rarely kills: dogs come off the drug and the bladder recovers. Scored
    # at the KIDNEY's 0.25 it supplied three quarters of a four-arm stack's whole mortality,
    # which was this module's own first wrong answer. ASSUMED, with no canine case-fatality
    # series found. See the module limits: the real cost of cystitis is that the arm STOPS, and
    # an arm that stops leaves its escape route open again -- a failure this model does not score.
    Organ.BLADDER: 0.02,
    Organ.LIVER: 0.20,
    Organ.LUNG: 0.30,
    Organ.NEURO: 0.10,
    Organ.IMMUNE: 0.08,
    Organ.PROCEDURAL: 1.00,
}


def _k(gamma_50: float | None = None) -> float:
    """The curve's exponent. k = 4 * gamma_50 is the standard logistic NTCP parameterisation."""
    g = STEEPNESS_GAMMA_50 if gamma_50 is None else gamma_50
    if g <= 0:
        raise ValueError("gamma_50 must be positive")
    return 4.0 * g


def complication_probability(total_consumed: float, gamma_50: float | None = None) -> float:
    """Chance of grade >= 3 toxicity once this much of an organ's tolerance is consumed.

    Logistic NTCP: 0 at no burden, 0.5 exactly at tolerance, saturating above it. Monotone in
    ``total_consumed`` by construction, which is what makes stacking arms cost something.
    """
    if total_consumed <= 0:
        return 0.0
    return 1.0 / (1.0 + (1.0 / total_consumed) ** _k(gamma_50))


def tolerance_consumed_by_observed_rate(
    observed: float, gamma_50: float | None = None
) -> float:
    """Invert the curve: the tolerance fraction that reproduces a published AE rate.

    This is the ONLY way a burden enters this module. ``observed`` is a canine grade >= 3
    toxicity rate for the modality given alone, from a cited series; the returned fraction is
    arithmetic on that measurement, not a judgement about it.
    """
    if not 0.0 < observed < 1.0:
        raise ValueError("observed rate must be strictly between 0 and 1")
    return (observed / (1.0 - observed)) ** (1.0 / _k(gamma_50))


@dataclass(frozen=True)
class ModalityToxicity:
    """One treatment modality, priced for harm against published canine toxicity.

    ``observed_grade3`` maps organ -> the grade >= 3 rate that modality causes ALONE in dogs,
    each entry answerable to ``source``. An organ absent from the mapping carries no burden,
    which is a statement of ignorance, not of safety: see ``organs_unpriced``.
    """

    name: str
    observed_grade3: dict[Organ, float]
    source: str
    #: Organs this modality is known to touch but for which no canine rate was found. Their
    #: presence makes any composition including this modality return None rather than a number.
    organs_unpriced: tuple[Organ, ...] = field(default_factory=tuple)
    #: Median survival in days this modality is reported to deliver, where a canine series
    #: reports one. Needed to ask whether the arm clears its own break-even tail.
    delivers_median_days: float | None = None
    #: Where a series reports how often that organ's toxicity actually KILLED the dog, that
    #: measurement replaces the assumed ORGAN_CASE_FATALITY for this modality. Lomustine is the
    #: case that forced this: 11 of 179 dogs became hepatotoxic and 7 of those 11 were
    #: euthanised for progressive liver failure, so its liver toxicity is roughly three times
    #: as lethal as the generic assumption. Using the assumption there would have understated
    #: the cost of the one arm whose harm is best documented.
    measured_case_fatality: dict[Organ, float] = field(default_factory=dict)
    #: A named, cited intervention that lowers one of the observed rates, and the rate it
    #: lowers it to. This is how an iatrogenic route gets CLOSED rather than merely counted:
    #: furosemide takes metronomic cyclophosphamide's cystitis from 30.3% to 10.2%.
    mitigation: tuple[str, Organ, float] | None = None

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("a modality must be named")
        if not self.source.strip():
            raise ValueError(f"{self.name}: a priced modality must cite its source")
        for organ, rate in self.observed_grade3.items():
            if not 0.0 < rate < 1.0:
                raise ValueError(f"{self.name}/{organ.value}: rate must be in (0, 1)")
        overlap = set(self.observed_grade3) & set(self.organs_unpriced)
        if overlap:
            raise ValueError(
                f"{self.name}: {[o.value for o in overlap]} both priced and unpriced"
            )
        for organ, cf in self.measured_case_fatality.items():
            if not 0.0 <= cf <= 1.0:
                raise ValueError(f"{self.name}/{organ.value}: case fatality must be in [0, 1]")
            if organ not in self.observed_grade3:
                raise ValueError(
                    f"{self.name}: case fatality for {organ.value} with no observed rate"
                )
        if self.mitigation is not None:
            label, organ, lowered = self.mitigation
            if not label.strip():
                raise ValueError(f"{self.name}: a mitigation must be named")
            if organ not in self.observed_grade3:
                raise ValueError(f"{self.name}: mitigation for an organ with no observed rate")
            if not 0.0 < lowered < self.observed_grade3[organ]:
                raise ValueError(
                    f"{self.name}: a mitigation must lower the rate it addresses"
                )

    def mitigated(self) -> ModalityToxicity:
        """The same modality with its cited mitigation applied. Unchanged if it has none."""
        if self.mitigation is None:
            return self
        label, organ, lowered = self.mitigation
        rates = dict(self.observed_grade3)
        rates[organ] = lowered
        return ModalityToxicity(
            name=f"{self.name} + {label}",
            observed_grade3=rates,
            source=self.source,
            organs_unpriced=self.organs_unpriced,
            delivers_median_days=self.delivers_median_days,
            measured_case_fatality=self.measured_case_fatality,
            mitigation=None,
        )

    def consumed(self, gamma_50: float | None = None) -> dict[Organ, float]:
        """Tolerance consumed per organ, derived from the observed rates."""
        return {
            organ: tolerance_consumed_by_observed_rate(rate, gamma_50)
            for organ, rate in self.observed_grade3.items()
        }


def compose_harm(
    modalities: tuple[ModalityToxicity, ...], gamma_50: float | None = None
) -> dict[str, object]:
    """Stack modalities on shared organs and report the treatment-caused mortality.

    Returns ``mortality`` of ``None`` when any modality has an unpriced organ: a programme
    whose harm is partly unmeasured does not get a number here, because a number would be read
    as knowledge. ``determined`` says which it is, and ``blocking`` names what is missing.
    """
    if not modalities:
        return {
            "mortality": 0.0,
            "determined": True,
            "per_organ": {},
            "blocking": (),
            "modalities": (),
        }
    total: dict[Organ, float] = {}
    # Where two modalities report different case fatalities for one organ, the composition takes
    # the WORST, because the dog has one liver and the more lethal insult is the one that counts.
    fatality: dict[Organ, float] = {}
    for modality in modalities:
        for organ, consumed in modality.consumed(gamma_50).items():
            total[organ] = total.get(organ, 0.0) + consumed
            cf = modality.measured_case_fatality.get(organ, ORGAN_CASE_FATALITY[organ])
            fatality[organ] = max(fatality.get(organ, 0.0), cf)

    per_organ = {
        organ.value: {
            "tolerance_consumed": round(consumed, 4),
            "grade3_probability": round(complication_probability(consumed, gamma_50), 4),
            "case_fatality": fatality[organ],
            "case_fatality_is_measured": any(
                organ in m.measured_case_fatality for m in modalities
            ),
        }
        for organ, consumed in sorted(total.items(), key=lambda kv: kv[0].value)
    }

    blocking = tuple(
        sorted(
            {
                f"{m.name}: {o.value}"
                for m in modalities
                for o in m.organs_unpriced
            }
        )
    )
    survive = 1.0
    for organ, consumed in total.items():
        survive *= 1.0 - complication_probability(consumed, gamma_50) * fatality[organ]
    return {
        "mortality": None if blocking else round(1.0 - survive, 4),
        "determined": not blocking,
        "per_organ": per_organ,
        "blocking": blocking,
        "modalities": tuple(m.name for m in modalities),
    }


def steepness_sensitivity(
    modalities: tuple[ModalityToxicity, ...],
    gammas: tuple[float, ...] = (0.5, 1.0, 2.0, 4.0),
) -> dict[str, object]:
    """Re-run the composition across the published range of curve steepness.

    ``STEEPNESS_GAMMA_50`` is a parameter rather than a measurement, so any verdict resting on
    it has to show what happens when it moves. ``spread`` is the range of mortality across the
    sweep: a verdict with a wide spread is a verdict about the parameter, not about the dog.
    """
    out: dict[str, float | None] = {}
    for g in gammas:
        got = compose_harm(modalities, gamma_50=g)
        out[str(g)] = got["mortality"]  # type: ignore[assignment]
    values = [v for v in out.values() if v is not None]
    return {
        "by_gamma": out,
        "spread": (round(max(values) - min(values), 4) if values else None),
        "determined": bool(values),
    }


def break_even_tail(lethal_window_days: float, mortality: float) -> float:
    """Median an intervention must deliver for its own mortality to be justified.

    Report 471's rule, unchanged and re-used rather than restated: survivors have to live past
    the window the disease would have killed them in, so the required median is
    ``window / (1 - mortality)``. Here ``mortality`` is composed rather than taken from one arm.
    """
    if not 0.0 <= mortality < 1.0:
        raise ValueError("mortality must be in [0, 1)")
    if lethal_window_days <= 0:
        raise ValueError("the lethal window must be positive")
    return lethal_window_days / (1.0 - mortality)
