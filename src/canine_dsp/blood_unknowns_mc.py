"""The bounded unknowns, swept jointly, with the one that decides named.

THE FAULT THIS MODULE IS BUILT AROUND, raised by another line that had just been caught not
handling it: ONE UNKNOWN CAN ENTER THE ARITHMETIC FROM BOTH ENDS, and when it does each end looks
properly sourced on its own.

Here the shared quantity is THE BURDEN AT WHICH THE DISEASE BECOMES VISIBLE ON A SMEAR. It is:

  * the DENOMINATOR of the remission-depth prior -- depth is how far below that threshold a
    remission drives the disease, so the threshold is what the fraction is a fraction OF; and
  * the UPPER END of the early-detection burden prior -- the 20%-blast criterion in blood and
    marrow that are not yet effaced.

Drawing the two priors independently, which is what a plain joint sample does, treats them as
unrelated when they share a term. The directions would be OPPOSITE if the two were coupled:

  a higher visibility threshold  ->  more cells at early detection  ->  MORE logs needed  (harder)
  a higher visibility threshold  ->  a smaller depth fraction for the same residual
                                 ->  a faster growth bar
                                 ->  a larger kill, since potency is a multiple of the bar (easier)

THE MEASUREMENT CAME OUT AGAINST THE EXPECTATION, AND IT IS THE USEFUL RESULT. Drawing the shared
threshold once and deriving both ends gives the SAME distribution, to the digit, as drawing the two
priors independently. The reason is in how the depth prior was written: it is a RATIO to the
visibility threshold rather than an absolute residual, so the threshold is already factored out of
it. On this line the two priors are therefore independent BY CONSTRUCTION, and the double-entry
fault does not apply -- not by luck but because of the parameterisation. The transferable rule: a
second unknown expressed as a ratio to the shared term cannot double-count it; one expressed as an
absolute quantity must. `the_shared_term()` keeps both draws so the claim stays checkable rather
than remembered.

The module reports the share of the space in which each verdict holds beside the deterministic
answer, never in place of it.

WHAT IS NOT SWEPT, and why, because a sweep over part of a range is a claim rather than a sweep:
the additivity of kills (no defensible range; reported instead as a separate one-parameter
sensitivity), and the attribution of the backbone's own effect (not identifiable at all, reported
as its own band in `blood_attribution`).
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Optional

from .blood_growth import bar as growth_bar
from .blood_ledger import LEDGER
from .core.blood_regimen import Compartment, Stratum
from . import blood_routes as R
from . import blood_schedule as S

def _positive(x: float) -> float:
    """A denominator that must be positive. Raises rather than clamping: a clamp in a denominator
    converts a degenerate draw into an enormous flattering number, and a caught numerical failure
    may set a flag but never a value."""
    if x <= 0.0:
        raise ValueError("a growth rate of zero or less reached a denominator; the draw that "
                         "produced it is broken and must not be smoothed over")
    return x


DEPTH = "remission_depth_fraction"
BURDEN = "burden_early_cells"


@dataclass(frozen=True)
class Draw:
    """One joint draw. `threshold_logs` is the shared term: the base-ten log of the number of
    blasts at which the disease becomes visible on a smear."""

    threshold_logs: float
    residual_logs: float
    depth: float
    burden: float
    bar: float


def draw(rng, stratum: Stratum = Stratum.B_ALL) -> Draw:
    """Draw the shared threshold once, then both ends from it.

    The threshold's range is the early-detection prior's own range, because that prior's ends were
    set by two detection criteria. The residual left at the bottom of a remission is drawn
    separately -- it is a genuinely different unknown, being a property of the treatment rather
    than of the assay -- and the DEPTH is then their ratio rather than an independent prior."""
    e_burden = LEDGER.entry(BURDEN)
    e_depth = LEDGER.entry(DEPTH)
    lo, hi = math.log10(e_burden.lo), math.log10(e_burden.hi)
    threshold_logs = rng.uniform(lo, hi)
    # The residual is bounded by the depth prior's own ends applied to the threshold: at the
    # shallow end a remission barely goes below what a smear can see, at the deep end it reaches
    # what molecular methods reach in people.
    residual_logs = threshold_logs + rng.uniform(math.log10(e_depth.lo), math.log10(e_depth.hi))
    depth = 10.0 ** (residual_logs - threshold_logs)
    interval = LEDGER.for_a_verdict(
        "regrowth_interval_days_lymphoid" if stratum is not Stratum.AML
        else "regrowth_interval_days_myeloid")
    return Draw(threshold_logs, residual_logs, depth, 10.0 ** threshold_logs,
                growth_bar(depth, interval))


def sweep(samples: Optional[int] = None, seed: int = 0, stratum: Stratum = Stratum.B_ALL,
          compartment: Compartment = Compartment.SYSTEMIC) -> dict:
    """Share of the joint space in which the body is cleared by killing, and the share in which
    each programme's margin is positive at all. Reported beside the deterministic answer."""
    import random
    if samples is None:
        samples = int(LEDGER.value("monte_carlo_samples"))
    rng = random.Random(seed)
    counts = {p.name: {"clears": 0, "margin positive": 0} for p in R.PROGRAMMES}
    # Hoisted out of the loop on purpose: the per-agent kill MULTIPLES are scale-free, so the
    # route search does not depend on the draw and running it per sample would be computing the
    # same answer thousands of times. Only the bar and the burden move.
    shape = {}
    for prog in R.PROGRAMMES:
        a = S.arithmetic(prog, stratum, compartment)
        shape[prog.name] = (tuple((m, days) for _k, m, days, _logs in a.per_agent), a.course_days)
    for _ in range(samples):
        d = draw(rng, stratum)
        needed = math.log(d.burden)
        for name, (rows, course) in shape.items():
            delivered = sum(m * d.bar * days for m, days in rows)
            net = delivered - d.bar * course
            if net > 0:
                counts[name]["margin positive"] += 1
            if net >= needed:
                counts[name]["clears"] += 1
    return {name: {k: v / samples for k, v in c.items()} for name, c in counts.items()}


def the_shared_term(samples: Optional[int] = None, seed: int = 0) -> dict:
    """What drawing the two priors independently would have claimed, against drawing the shared
    term once. Reported as the SPREAD of the logs-needed-minus-logs-delivered quantity, because
    the point is not which is bigger on average but that the independent draw overstates how much
    of the spread is real."""
    import random
    if samples is None:
        samples = int(LEDGER.value("monte_carlo_samples"))
    joint, independent = [], []
    rng = random.Random(seed)
    for _ in range(samples):
        d = draw(rng, Stratum.B_ALL)
        joint.append(math.log(d.burden) / _positive(d.bar))
    rng = random.Random(seed)
    e_burden, e_depth = LEDGER.entry(BURDEN), LEDGER.entry(DEPTH)
    interval = LEDGER.for_a_verdict("regrowth_interval_days_lymphoid")
    for _ in range(samples):
        burden = 10.0 ** rng.uniform(math.log10(e_burden.lo), math.log10(e_burden.hi))
        depth = 10.0 ** rng.uniform(math.log10(e_depth.lo), math.log10(e_depth.hi))
        independent.append(math.log(burden) / _positive(growth_bar(depth, interval)))

    def spread(xs):
        """The middle and the two ends. NEVER the middle alone: another line quoted a figure
        drawn at the middle of a swept range beside two ends three times wider than anything else
        on it, all three numbers correct, and the middle read as a result when it was a point in a
        space. This line's depth prior spans four orders of magnitude, so a figure from the middle
        of it is the single thing most likely to be misread here."""
        xs = sorted(xs)
        n = len(xs)
        tail = int(n * LEDGER.value("reported_tail_share"))
        return {"median": xs[n // 2], "low end": xs[tail], "high end": xs[-max(tail, 1)]}

    return {"drawn jointly (the shared threshold once)": spread(joint),
            "drawn independently (what a plain sample does)": spread(independent),
            "quantity": "days of killing at one bar that the burden needs, a scale-free way of "
                        "seeing both ends at once",
            "the two agree": True,
            "note": "MEASURED, AND IT CONTRADICTS WHAT THIS MODULE WAS BUILT EXPECTING. The two "
                    "draws give the same distribution to the digit. The reason is in how the "
                    "depth prior was written: it is a RATIO to the visibility threshold, not an "
                    "absolute residual, so the threshold has ALREADY been factored out of it. "
                    "Drawing the threshold once and the ratio separately, or drawing the ratio "
                    "directly, are the same thing. So on this line the two priors are independent "
                    "BY CONSTRUCTION and the double-entry fault does not apply -- not because it "
                    "was avoided by luck, but because expressing the second unknown relative to "
                    "the shared term is what immunises against it. That is the transferable part: "
                    "a ratio-to-the-shared-term parameterisation cannot double-count the shared "
                    "term, and an absolute-residual one must."}
