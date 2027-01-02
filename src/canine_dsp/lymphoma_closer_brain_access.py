"""M.155. THE ROW TURNS ON A QUOTIENT, AND THE HALF THAT HAS NOT BEEN READ IS THE DENOMINATOR.

PROVISIONAL UNDER RULE 18(a). THE ROW'S STATE IS UNCHANGED -- OPEN AT M.147, OPEN NOW. Nothing here is reported
as a closure, and the condition that is missing is named in the same place as the finding.

WHERE THE ROW STANDS. After M.153 refuted panobinostat, the B CNS row reduces to ONE NUMBER: hydroxychloroquine's
brain access. Swept against the live model, the row FAILS ONLY AT 0.11 (requirement 0.11933 against the 0.11900
floor, bisected to 1e-4) and CLOSES at 0.20, 0.30 and 0.66. So the verdict is decided by where inside its range
that single figure sits.

THAT FIGURE IS A QUOTIENT, AND NOTHING HAD EVER SAID SO. Access here means brain-to-TUMOUR, because the closer's
potency is calibrated against the measured canine TUMOUR concentration. So
      access = (brain : plasma) / (tumour : plasma)
and the row's verdict depends on BOTH. M.118 built it from a rat CHLOROQUINE brain-to-plasma ratio of 11-66, read
as a ceiling because hydroxychloroquine is less lipophilic -- a cross-compound transfer on the numerator, with the
denominator carried as a bare 100.

THE NUMERATOR IS NOW MEASURED, FOR THE RIGHT DRUG AND IN A PRIMATE, AND IT WAS READ IN FULL. PMID 33519466
(DOI 10.3389/fphar.2020.602880, Peking University Third Hospital / Pharmaron, Front Pharmacol). Cynomolgus
macaques, HPLC-MS/MS, tissue LLOQ 0.40 ng/mL, ten tissues. Table 3 gives brain Kp(tissue/plasma) = 21.99 +/- 0.11
on a brain concentration of 59.85 +/- 11.81 ng/g. A SECOND, INDEPENDENT measurement agrees on the direction:
PMID 8593253 (Chirality 1995) found HCQ LOWEST in brain of eleven rat tissues. Both are HYDROXYCHLOROQUINE
ITSELF, so rule 15's cross-compound problem disappears on this half -- and 21.99 sits INSIDE the old 11-66, so
M.118's range is CORROBORATED rather than contradicted; what changes is that its central value can now be
measured instead of chosen.
WHICH END, AND WHICH STATE, because the paper's own headline finding is that tissue-to-plasma ratios RISE over
time as plasma falls faster than tissue: Kp(tissue/plasma) is reported ONLY for group F (the paper says so -- in
group E the terminal plasma was below quantification), group F is n = 2, and those animals were euthanised 120 h
after the first dose having been dosed through day 5, i.e. ROUGHLY 20-24 h AFTER THE LAST DOSE. That is
near-steady-state rather than deep washout, which is the defensible end, and it is stated rather than assumed.
Further conditions, all unfavourable and none hidden: the monkeys are HEALTHY, not tumour-bearing; and the figure
is WHOLE-BRAIN HOMOGENATE, not CSF and not a brain tumour.

THE QUOTIENT WOULD CLOSE THE ROW, WHICH IS EXACTLY WHY IT IS NOT BEING REPORTED AS ONE.
      21.99 / 100 = 0.22, and the row closes at access >= 0.20.
THE DENOMINATOR IS THE ONE FIGURE THAT HAS NOT BEEN READ. PMID 24991836 (DOI 10.4161/auto.29165, Colorado State,
30 pet dogs with spontaneous NHL) is the source of "a 100-fold increase in HCQ in tumors compared with plasma".
PMC DOES NOT SERVE ITS BODY, and two attempts at the article page were refused by the fetch service's shared rate
limit (the limit is the service's, not the journal's). A PubMed search for any second canine source returns ONLY
THIS PAPER. So from what can be read there is no n for the tumour measurement, no timing relative to dosing, and
no statement of the matrix. Under rule 18(a) a load-bearing figure comes from the body, so the quotient CANNOT
pass the gate, and a closure resting on it would be a closure resting on an unread number.

AND THE ARGUMENT CUTS BOTH WAYS, WHICH IS THE REASON THE BODY DECIDES IT RATHER THAN A JUDGEMENT. A whole-brain
homogenate counts drug sequestered in the lysosomes of normal brain cells -- hydroxychloroquine is lysosomotropic,
so total tissue drug OVERSTATES what is free in the extracellular space where a tumour cell sits. That argues the
numerator is flattered. But the denominator is ALSO a tumour homogenate, so homogenate-over-homogenate may be the
correct like-for-like and the two overstatements may largely cancel. WHICH OF THOSE IS TRUE DEPENDS ON THE
MATRIX AND TIMING OF THE CANINE MEASUREMENT -- i.e. on precisely the body that could not be read.

THE NEXT STEP, NAMED, AND IT IS NOT AN ASSAY. Read PMID 24991836's body (the fetch limit is transient; the DOI
resolves to the journal, and the trial also has a CSU institutional record), then recompute the quotient from the
store and run the contradicting guards. If the canine tumour figure survives at ~100 with a comparable matrix and
timing, the row closes on a measured quotient; if it was read at a flattering time or in a different matrix, the
access falls and the row fails by more. Either way the row is DECIDED by a figure that already exists and has
been published -- so it is not open for want of evidence, it is open for want of a reading.
"""
from __future__ import annotations

PROVISIONAL = True
MISSING_CONDITION = ("rule 18(a): the DENOMINATOR (canine tumour-to-plasma ~100x, PMID 24991836) is ABSTRACT_ONLY "
                     "-- PMC does not serve the body and the fetch service's shared rate limit refused the article "
                     "page twice. No n, no timing, no matrix can be read for it.")

ROW_STATE_AT_M147 = "OPEN"
ROW_STATE_NOW = "OPEN"

#: The row's verdict by the closer's brain access, computed against the live model.
VERDICT_BY_BRAIN_ACCESS = {0.11: "OPEN", 0.20: "CLOSES", 0.30: "CLOSES", 0.66: "CLOSES"}
EXACT_REQUIREMENT_AT_011 = 0.11933
from .lymphoma_cart_transfer import TRANSFER_PRIOR_FLOOR  # M.171: ONE definition, derived from the prior, not a local copy.

#: access = (brain:plasma) / (tumour:plasma). Both halves decide the row; only one has been read in full.
NUMERATOR = {
    "value": 21.99, "sd": 0.11, "quantity": "brain Kp(tissue/plasma) for hydroxychloroquine",
    "source": "PMID 33519466, Table 3", "species": "cynomolgus macaque (PRIMATE)", "n": 2,
    "group": "F only -- group E's terminal plasma was below quantification, so no tissue/plasma ratio exists there",
    "timing": "euthanised 120 h after first dose, dosed through day 5, so ~20-24 h after the LAST dose "
              "(near-steady-state, not deep washout)",
    "matrix": "WHOLE-BRAIN HOMOGENATE -- not CSF, not a brain tumour",
    "state": "HEALTHY animals, not tumour-bearing",
    "read_to": "FULL TEXT", "grade": "MEASURED, right drug, primate",
    "corroboration": "PMID 8593253 found HCQ lowest in brain of eleven rat tissues -- same direction, HCQ itself",
}
DENOMINATOR = {
    "value": 100.0, "quantity": "canine tumour-to-plasma ratio for hydroxychloroquine",
    "source": "PMID 24991836, 30 pet dogs with spontaneous NHL",
    "read_to": "ABSTRACT_ONLY", "grade": "UNREAD AT SOURCE",
    "what_is_unknown": ("n for the tumour measurement, timing relative to dosing, and the matrix it was "
                        "measured in -- all of which decide whether the quotient is like-for-like"),
    "second_source": "none -- a PubMed search for another canine source returns only this paper",
}
IMPLIED_ACCESS = 0.22

#: M.118's basis, now corroborated rather than contradicted.
SUPERSEDED_BASIS = ("rat CHLOROQUINE brain-to-plasma 11-66 read as a ceiling because HCQ is less lipophilic. The "
                    "macaque figure 21.99 falls INSIDE that range, so the range stands; what changes is that the "
                    "central value is measurable rather than chosen, and for the right compound.")


def the_row_state_is_unchanged_and_nothing_is_reported_as_closed() -> bool:
    """Guard: this section must not be readable as a closure. The row stays OPEN and the requirement at the
    currently admissible access must still miss the floor."""
    return (ROW_STATE_AT_M147 == ROW_STATE_NOW == "OPEN"
            and EXACT_REQUIREMENT_AT_011 > TRANSFER_PRIOR_FLOOR and PROVISIONAL)


def the_missing_condition_is_named_with_the_finding() -> bool:
    """Guard: rule 18 requires the missing condition in the SAME place as the finding, never a footnote."""
    return ("18(a)" in MISSING_CONDITION and DENOMINATOR["read_to"] == "ABSTRACT_ONLY"
            and NUMERATOR["read_to"] == "FULL TEXT")


def the_access_is_a_quotient_and_both_halves_are_graded() -> bool:
    """Guard: the figure is a ratio of two measurements, and each must carry its own grade and reading depth. The
    defect this prevents is grading a quotient by its better half."""
    return (abs(NUMERATOR["value"] / DENOMINATOR["value"] - IMPLIED_ACCESS) < 0.005
            and NUMERATOR["grade"] != DENOMINATOR["grade"])


def the_quotient_would_close_the_row_which_is_why_it_is_held() -> bool:
    """Guard: the implied access must fall on the CLOSING side of the sweep, so the reason for holding the finding
    is visible -- it is held because it would close the row on an unread number, not because it is weak."""
    return (IMPLIED_ACCESS >= min(a for a, v in VERDICT_BY_BRAIN_ACCESS.items() if v == "CLOSES")
            and VERDICT_BY_BRAIN_ACCESS[0.11] == "OPEN")


def the_old_range_is_corroborated_not_contradicted() -> bool:
    """Guard: a transfer from another compound cannot contradict a number for this one, at most bound it (rule 15).
    The macaque value must sit inside the superseded range, and the section must say so."""
    return 11.0 <= NUMERATOR["value"] <= 66.0 and "INSIDE" in SUPERSEDED_BASIS


def the_row_is_open_for_want_of_a_reading_not_of_evidence() -> bool:
    """Guard: the distinction the standing rules turn on. The deciding figure is already published, so this is not
    a row waiting on an experiment -- and the next step must be a reading, never an assay."""
    d = (__doc__ or "").lower()
    return "not an assay" in d and "want of a reading" in d
