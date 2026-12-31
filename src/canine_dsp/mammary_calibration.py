"""Does the model reproduce this disease's own measured results?

WHY THIS MODULE EXISTS. A sibling line found that its route table read "open everywhere" while a
combination it contained had put 12 of 21 dogs into complete remission, and treated the
disagreement as a FAULT IN THE MODEL rather than as a finding to publish. The lesson transfers
directly to this line, whose headline is that none of 695 route-by-site cells closes: that shape is
the signature of something unmeasured being charged at its worst possible value, and a flat
worst case is not conservatism, it is a wrong number with a reassuring label.

So the measured results of this disease are built in here as TESTS THE MODEL MUST PASS, each read
as the range its own denominator supports rather than as a point. A test that fails names the input
that causes it; a test that passes is a statement that the verdict rests on the disease's own
results rather than only on an internally consistent arithmetic.

WHAT THIS DOES NOT DO. It does not tune anything to make a test pass. Where a test fails, the fix
is to the input that is wrong, with the reason written down, or the failure stands on the record.
"""
from __future__ import annotations

import numpy as np

from canine_dsp import mammary_closure as cl
from canine_dsp import mammary_model as mm
from canine_dsp import mammary_net_survival as ns
from canine_dsp.mammary_evidence import LEDGER


def _jeffreys(events: int, total: int) -> tuple[float, float]:
    """The interval a count of this size actually supports, Jeffreys 95%."""
    from scipy import stats
    lo = 0.0 if events == 0 else float(stats.beta.ppf(0.025, events + 0.5, total - events + 0.5))
    hi = 1.0 if events == total else float(
        stats.beta.ppf(0.975, events + 0.5, total - events + 0.5))
    return lo, hi


#: Every measured result the model can be asked to reproduce. EACH ONE NAMES THE ARM IT ANCHORS --
#: the stratum, the operation and whether adjuvant treatment was given -- because a test that
#: compares a prediction for one arm against a measurement from another is not a weak test, it is a
#: lying one. This line's first version did exactly that: it compared a STAGE 0 prediction against
#: a recurrence proportion from a 350-dog cohort spanning EVERY stage, and the test passed on a
#: numerical coincidence between the stage-0 uncured share and the all-stage recurrence share. Two
#: unrelated quantities that happened to land within half a point of each other.
#:
#: `stage` None means the anchor is a mixture over strata and may only be compared with a
#: prediction mixed over the same strata at their own prevalences.
MEASURED = (
    {"result": "local recurrence in the operated field",
     "events": 76, "dogs": 350, "source": "nguyen2018",
     "stage": None, "operation": "complete excision", "adjuvant": False, "days": 730},
    {"result": "any progression",
     "events": 154, "dogs": 350, "source": "nguyen2018",
     "stage": None, "operation": "complete excision", "adjuvant": False, "days": 730},
    {"result": "local recurrence",
     "events": 2, "dogs": 26, "source": "finocchiaro2018",
     "stage": None, "operation": "complete excision", "adjuvant": True, "days": 730},
    {"result": "distant recurrence",
     "events": 0, "dogs": 29, "source": "finocchiaro2018",
     "stage": None, "operation": "complete excision", "adjuvant": True, "days": 730},
)


class ArmMismatch(Exception):
    """Raised when a prediction is compared with a measurement from a different arm."""


def _check_same_arm(anchor: dict, stage: str | None, adjuvant: bool,
                    days: int | None = None) -> None:
    """Stage, adjuvant AND HORIZON. The third was found after the first two were fixed: the model
    was predicting a LIFETIME state (is she uncured and never cleared) and comparing it with a
    TWO-YEAR event (did she recur by then). Every one of these cohorts reports a two-year outcome,
    and a dog who will recur in year four has not recurred in year two."""
    if days is not None and anchor.get("days") not in (None, days):
        raise ArmMismatch(
            f"{anchor['result']!r} is measured at {anchor['days']} days and the prediction is at "
            f"{days}; a lifetime state is not a two-year event")
    if anchor["stage"] is not None and anchor["stage"] != stage:
        raise ArmMismatch(
            f"{anchor['result']!r} is measured in {anchor['stage']!r} and the prediction is for "
            f"{stage!r}; stage-match it or mix the prediction over the same strata")
    if anchor["adjuvant"] != adjuvant:
        raise ArmMismatch(
            f"{anchor['result']!r} is measured "
            f"{'with' if anchor['adjuvant'] else 'without'} adjuvant treatment and the prediction "
            f"is {'with' if adjuvant else 'without'} it")


def _stage_weights() -> dict[str, float]:
    """How the strata are distributed, so a mixed anchor meets a mixed prediction."""
    w = {s: float(LEDGER.get(f"prevalence.{k}", "calibration").central())
         for s, k in STAGE_PREVALENCE.items()} if STAGE_PREVALENCE else {}
    if not w:
        # equal weights would be a fabricated distribution; refuse instead
        raise ArmMismatch("no stage prevalence is declared, so a mixed anchor cannot be met")
    total = sum(w.values())
    return {s: v / total for s, v in w.items()}


#: Set when this line declares stage prevalences; empty means a mixed anchor cannot be used.
STAGE_PREVALENCE: dict[str, str] = {
    "stage 0": "stage_0", "stage I": "stage_i", "stage II": "stage_ii",
    "stage IIIA": "stage_iiia", "stage IIIB": "stage_iiib",
}


def ranges() -> tuple[dict, ...]:
    """What each measured result actually supports, given its denominator."""
    out = []
    for a in MEASURED:
        lo, hi = _jeffreys(a["events"], a["dogs"])
        out.append({**a, "point": a["events"] / a["dogs"],
                    "range the count supports": (lo, hi)})
    return tuple(out)


def recurrence_predicted(programme=None, stage: str = "stage 0", site_key: str = "operated field",
                         n: int = 20000, treated: bool = True, days: int = 730) -> dict:
    """The share of dogs in whom the model says disease is present and growing at the end.

    A dog recurs, in this model's terms, if the operation did not cure her AND the programme does
    not drive her burden to one cell. The two are different questions and the model answers both,
    which is the separation the sibling line had to build and this line already had.
    """
    programme = programme or cl.RECORDED
    rng = np.random.default_rng(101)
    d = mm.draw_shared(rng, n, stage)
    doses = dict(programme.doses) if treated else {"mastectomy": 1.0}
    import canine_dsp.mammary_toxicity as tox
    p = mm.burden_path(tox.Programme(programme.key, doses), site_key,
                       np.random.default_rng(101), d, (), stage)
    uncured = p["needs clearing at all"]
    cleared = p["lowest ln burden"] <= 0.0
    # A RECURRENCE IS A DETECTABLE DEPOSIT BY A GIVEN DAY, not a cell that will grow some day.
    # Time for what is left at the end of the course to reach a deposit anyone would find, at this
    # stratum's own growth rate -- which is why the growth rate had to be made per stratum before
    # this test could mean anything.
    detectable_log10 = 9.0        # about a cubic centimetre; the burden prior's own upper anchor
    remaining = np.maximum(p["final ln burden"], 0.0)
    to_detect = (detectable_log10 * np.log(10.0) - remaining) / np.maximum(d.growth, 1e-9)
    in_time = to_detect <= max(days - p["course days"], 0)
    recurs = uncured & ~cleared & in_time
    return {"stage": stage, "site": site_key, "treated": treated, "by day": days,
            "share the operation cured": float(1.0 - uncured.mean()),
            "share the programme clears, among the uncured": float(
                cleared[uncured].mean()) if uncured.any() else float("nan"),
            "predicted recurrence": float(recurs.mean())}


TWO_KINDS_OF_UNCERTAINTY = """Entry 18 found this and left it
unfixed, with the direction deliberately not guessed. Here is the direction, and it is not the one
the finding implied.

`recurrence_predicted` draws n samples in which TWO different kinds of uncertainty vary together:

    EPISTEMIC -- the growth rate, the residual burden, the lethal burden and the immune capacity are
    PRIORS OVER QUANTITIES THAT HAVE ONE TRUE VALUE. The burden prior's own note says it is "uniform
    on the logarithm, which is the uninformative choice". There is no sense in which a share of that
    prior is a share of dogs.

    ALEATORY -- the cure state is drawn per dog, `rng.random(n) >= pi`, at a cure fraction that is a
    fitted constant. It really does differ between dogs in the same world. The responding state added
    in entry 22 is the same kind.

So `recurs.mean()` is a share of (parameter, dog) PAIRS, which is neither a share of dogs nor a share
of the parameter space, and it was being compared against 154 of 350 dogs.

THE POINT ESTIMATE IS NOT BIASED BY THIS, which is why the fix is smaller than the finding sounded.
The mixed mean is E over theta of the per-dog share at theta, by Fubini, so the scalar is already the
right central quantity. WHAT IT CANNOT EXPRESS IS THE SPREAD: one number hides how much the predicted
share moves across the parameter space, and it was being tested against a Jeffreys interval that
represents SAMPLING IN 350 DOGS and nothing else. A test of that shape asks whether a point lies in an
interval built from the wrong source of variation.

`nested_recurrence` separates them: an outer loop over the epistemic quantities, an inner loop over
dogs at each drawn world. It reports the per-dog share WORLD BY WORLD, so the prediction becomes an
interval that can be compared with the measurement's interval on its own terms.

WHAT IS STILL MIXED, stated because it bounds the result: the per-agent kill, access and harm draws
are made inside `burden_path` and still vary along the INNER axis. They are epistemic too. So the
outer spread reported here is a LOWER BOUND on the true epistemic spread, and separating them further
would widen the predicted interval, never narrow it."""


def nested_recurrence(treated: bool, stage: str = "stage 0", site_key: str = "operated field",
                      outer: int = 300, inner: int = 400, days: int = 730) -> dict:
    """The predicted share of DOGS, world by world, instead of smeared across both axes."""
    import canine_dsp.mammary_toxicity as tox
    programme = cl.RECORDED
    doses = dict(programme.doses) if treated else {"mastectomy": 1.0}
    rng = np.random.default_rng(5150)
    epistemic = mm.draw_shared(rng, outer, stage)          # one row per world
    shares = np.empty(outer)
    for j in range(outer):
        world = mm.Draw(
            growth=np.full(inner, epistemic.growth[j]),
            burden_log10=np.full(inner, epistemic.burden_log10[j]),
            lethal_log10=np.full(inner, epistemic.lethal_log10[j]),
            immune_capacity_log10=np.full(inner, epistemic.immune_capacity_log10[j]),
            n=inner)
        inner_rng = np.random.default_rng(900000 + j)
        p = mm.burden_path(tox.Programme(programme.key, doses), site_key, inner_rng, world, (),
                           stage)
        uncured = p["needs clearing at all"]
        cleared = p["lowest ln burden"] <= 0.0
        remaining = np.maximum(p["final ln burden"], 0.0)
        to_detect = ((9.0 * np.log(10.0) - remaining)
                     / np.maximum(world.growth, 1e-9))
        in_time = to_detect <= max(days - p["course days"], 0)
        shares[j] = float((uncured & ~cleared & in_time).mean())
    return {
        "stage": stage, "treated": treated, "worlds": outer, "dogs per world": inner,
        "share of dogs, median world": float(np.median(shares)),
        "share of dogs, 5th to 95th world": (float(np.percentile(shares, 5)),
                                             float(np.percentile(shares, 95))),
        "mixed scalar, for comparison": float(shares.mean()),
        "what is still mixed": ("the per-agent kill, access and harm draws are epistemic and still "
                                "vary along the inner axis, so this spread is a LOWER BOUND"),
    }


THE_TWO_AXES_DECOMPOSE_CLEANLY = """Running the separation gives a sharper result than the finding
predicted, and it makes the right form of the calibration test obvious.

THE EPISTEMIC AXIS DECIDES WHETHER A WORLD CLEARS AT ALL. THE ALEATORY AXIS DECIDES WHICH DOGS WERE
UNCURED. They do not interact, because the clearing condition is BINARY -- a kill below 1.0 times
growth never drives anyone to one cell, so within one drawn world either the programme clears
everybody or it clears nobody. The share of dogs predicted to recur in a non-clearing world is
therefore just that stratum's uncured fraction, and that is what the run shows:

    stage        uncured fraction   95th-percentile world   worlds that fail to clear
    stage 0            0.201               0.223                      34%
    stage II           0.640               0.672                      94%
    stage IIIA         1.000               1.000                     100%
    stage IIIB         0.739               0.775                     100%

(The 95th percentile sits a little above the uncured fraction because 400 dogs per world carry
binomial noise, not because any world exceeds it.)

SO THE MIXED SCALAR IS A PRODUCT OF TWO INCOMMENSURABLE THINGS: P(the world fails to clear) times
P(a dog was not cured). At stage 0 that is a third of the parameter space times a fifth of the dogs,
reported as 0.068 and compared against a count of 350 dogs. THE SCALAR DESCRIBES NO WORLD THAT EXISTS
-- the median world at stage 0 predicts that NOBODY recurs, and the worlds that are not the median
predict up to 22%. An average over a bimodal distribution lands in the gap between its modes.

WHAT THE CALIBRATION TEST SHOULD THEREFORE ASK. Not "does a smeared scalar fall inside a sampling
interval built from 350 dogs", but "is there a world in the prior whose predicted share of dogs
matches the measured share". That question is decidable and is what `nested_recurrence` returns. It is
also the honest one for this line, whose whole verdict is that nothing clears: in 100% of worlds at
stage IIIA and IIIB the programme clears nobody, and the per-dog share is then fixed by the operation
alone, which is exactly the finding that the operation is the only thing on this line doing any
curing."""


def mixed_recurrence(treated: bool, site_key: str = "operated field", n: int = 8000,
                     days: int = 730) -> float:
    """The prediction mixed over the strata at their own prevalences, to meet a mixed anchor."""
    w = _stage_weights()
    return sum(v * recurrence_predicted(stage=s, site_key=site_key, n=n, treated=treated,
                                        days=days)["predicted recurrence"]
               for s, v in w.items())


def nested_mixed_recurrence(treated: bool, site_key: str = "operated field", outer: int = 240,
                            inner: int = 300, days: int = 730) -> dict:
    """The stage-mixed prediction WORLD BY WORLD, to meet a mixed anchor on its own terms.

    A world is one draw of the quantities that are shared across the strata -- the residual burden,
    the lethal burden, the immune capacity -- together with each stratum's own growth rate, since
    that prior is per stratum. Aligning on the shared quantities is what makes it one world rather
    than five unrelated ones; mixing five independent draws would average away exactly the
    correlation that makes the spread real.
    """
    import canine_dsp.mammary_toxicity as tox
    programme = cl.RECORDED
    doses = dict(programme.doses) if treated else {"mastectomy": 1.0}
    w = _stage_weights()
    shared = mm.draw_shared(np.random.default_rng(24601), outer, "stage IIIB")
    growth = {s: mm.LEDGER.get(mm.GROWTH_BY_STAGE[s], "nested").draw(
        np.random.default_rng(777), outer) for s in w}

    shares = np.zeros(outer)
    for j in range(outer):
        total = 0.0
        for stage, weight in w.items():
            world = mm.Draw(growth=np.full(inner, growth[stage][j]),
                            burden_log10=np.full(inner, shared.burden_log10[j]),
                            lethal_log10=np.full(inner, shared.lethal_log10[j]),
                            immune_capacity_log10=np.full(inner, shared.immune_capacity_log10[j]),
                            n=inner)
            p = mm.burden_path(tox.Programme(programme.key, doses), site_key,
                               np.random.default_rng(31000 + 97 * j), world, (), stage)
            uncured = p["needs clearing at all"]
            cleared = p["lowest ln burden"] <= 0.0
            remaining = np.maximum(p["final ln burden"], 0.0)
            to_detect = (9.0 * np.log(10.0) - remaining) / np.maximum(world.growth, 1e-9)
            in_time = to_detect <= max(days - p["course days"], 0)
            total += weight * float((uncured & ~cleared & in_time).mean())
        shares[j] = total
    return {"treated": treated, "worlds": outer, "dogs per world": inner,
            "median world": float(np.median(shares)),
            "5th to 95th world": (float(np.percentile(shares, 5)),
                                  float(np.percentile(shares, 95))),
            "full range": (float(shares.min()), float(shares.max())),
            "mixed scalar": float(shares.mean())}


def does_any_world_predict_the_measurement(result: str = "any progression", treated: bool = False,
                                           outer: int = 240, inner: int = 300) -> dict:
    """The calibration test in the form entry 23 says it should take.

    NOT "does a smeared scalar fall inside an interval built from sampling in 350 dogs", but "is
    there a world in the prior whose predicted share of DOGS matches the measured share". The two
    questions have different answers, and only the second is a test of the model.
    """
    a = next(x for x in MEASURED if x["result"] == result)
    lo, hi = _jeffreys(a["events"], a["dogs"])
    r = nested_mixed_recurrence(treated=treated, outer=outer, inner=inner)
    wlo, whi = r["full range"]
    overlaps = not (whi < lo or wlo > hi)
    median_inside = lo <= r["median world"] <= hi
    # OVERLAP WITH THE TAIL IS NOT A PASS. A prior wide enough to touch any measurement would
    # "predict" everything, so the grade is the MEDIAN world; the span is reported beside it to say
    # how much of the prior has to be given up to reach the measurement.
    grade = ("PASSES at the median world" if median_inside
             else "FAILS: only the tail of the prior reaches the measurement" if overlaps
             else "FAILS: no world in the prior reaches the measurement")
    return {"anchor": result, "measured": f"{a['events']} of {a['dogs']}",
            "measured range": (lo, hi), "worlds span": (wlo, whi),
            "median world": r["median world"], "mixed scalar": r["mixed scalar"],
            "median world inside the measurement": median_inside,
            "some world reaches the measurement": overlaps,
            "grade": grade,
            "the old scalar test passed": lo <= r["mixed scalar"] <= hi}


def tests(n: int = 8000) -> tuple[dict, ...]:
    """Each measured result against the model's prediction FOR THE SAME ARM.

    Every comparison here is arm-matched through `_check_same_arm`, which raises rather than
    quietly comparing a stratum with a cohort. The mixed anchors are met by a prediction mixed
    over the same strata at the prevalences measured in the same 433 dogs.
    """
    out = []
    by_result = {a["result"]: a for a in MEASURED}

    # A FOURTH KIND OF ARM MISMATCH, THE SITE, after stage, adjuvant and horizon. This model
    # charges every uncured dog a residual AT WHATEVER SITE IS ASKED ABOUT, so what it predicts is
    # not "did disease come back in the operated field" but "is this dog uncured and does her
    # disease become detectable" -- which is the ANY-PROGRESSION anchor, not the local-recurrence
    # one. Matching it against 76 of 350 local recurrences was comparing a whole-dog quantity with
    # a one-site measurement. Stated plainly because the change moves the test in the model's
    # favour: 154 of 350 is a looser bar than 76 of 350, and the reason for switching is the
    # model's own quantity, not the bar's width. THE TEST STILL FAILS after the switch.
    a = by_result["any progression"]
    _check_same_arm(a, None, False, 730)
    lo, hi = _jeffreys(a["events"], a["dogs"])
    pred = mixed_recurrence(treated=False, n=n)
    out.append({"test": "any progression, surgery alone, mixed over the strata",
                "measured range": (lo, hi), "model says": pred, "inside": lo <= pred <= hi})

    a = by_result["local recurrence"]
    _check_same_arm(a, None, True, 730)
    lo, hi = _jeffreys(a["events"], a["dogs"])
    pred = mixed_recurrence(treated=True, n=n)
    out.append({"test": "local recurrence, the treated arm, mixed over the strata",
                "measured range": (lo, hi), "model says": pred, "inside": lo <= pred <= hi})

    # the two halves of the model against each other, which is internal and stage-matched
    d = mm.draw_shared(np.random.default_rng(7), n, "stage 0")
    p = mm.burden_path(cl.RECORDED, "operated field", np.random.default_rng(7), d, (), "stage 0")
    fitted = float(ns.SURGERY_ALONE["stage 0"].cure_fraction)
    drawn = p["share the operation already cured"]
    out.append({"test": "the clearing half and the survival half agree on who the operation cured",
                "measured range": (fitted - 0.02, fitted + 0.02), "model says": drawn,
                "inside": abs(drawn - fitted) <= 0.02})

    # THE ONE THAT FAILS, AND IT IS LEFT FAILING. Both sides of this one are now mixed the same
    # way, so the failure is not an arm mismatch: the trial measured 2 of 26 against 76 of 350 and
    # the model predicts the same recurrence share treated as untreated, because its clearing half
    # asks a BINARY question -- cleared or not -- and a kill below 1.0 times growth never clears
    # anybody, so a drug that slows the disease registers as exactly zero. The trial measures the
    # slowing. The benefit this programme does buy lives in the outcome column.
    treated = mixed_recurrence(treated=True, n=n)
    untreated = mixed_recurrence(treated=False, n=n)
    out.append({"test": "the model reproduces the DIFFERENCE the trial measured between the arms",
                "measured range": (0.05, 0.30), "model says": max(untreated - treated, 0.0),
                "inside": 0.05 <= (untreated - treated) <= 0.30})
    return tuple(out)


def failing(n: int = 20000) -> tuple[dict, ...]:
    """The tests the model does NOT pass. This is the function to quote, not the prose."""
    return tuple(t for t in tests(n) if not t["inside"])


def what_a_failure_means() -> str:
    return (
        "A FAILING CALIBRATION TEST IS A STATEMENT ABOUT AN INPUT, NOT ABOUT THE DISEASE. Each one "
        "names a quantity the model charges at a value the disease's own results contradict. The "
        "first version of this module failed test 1 and test 2 outright, predicting that every dog "
        "recurs, because the clearing half charged EVERY dog a residual burden of at least a "
        "thousand cells while the survival half fitted a cure fraction of 78 per cent in the same "
        "stratum. Scoping the clearing question to the dogs the operation did not cure is what "
        "reconciled them. The shortfall itself did not move and was never the thing at fault: an "
        "uncured dog still needs 1.33 times growth and still gets 0.43.")
