"""Section M.54. Every figure a record USES is pinned, in that record, to the paper reporting it.

This replaces a sweep, and the reason is the point. A sweep is a snapshot: section M.46's citation pass re-fetched 41
load-bearing PMIDs and found them all on topic, but it cannot cover a record written after it ran, and this line's own
census says 164 further PMIDs sit in catalogue prose that the sweep never read. A test covers records written after it.

Three checks, and the first is deliberately NOT keyed to the figure's digits -- the same number means different things in
different records, so matching digits either passes trivially or fails on a coincidence:

1. **PINNED.** For every agent in the reported programme, the field that justifies its potency must carry a pointer
   (a PMID or a DOI) AND must state the quantity in the units the model consumes, so a reader checking the citation
   checks the number being used rather than a different one from the same paragraph.
2. **NOT BUNDLED.** A field may not state more distinct claims than it carries pointers. This is the bundling fault one
   level down from the rows and the marks: a field holding two claims and one pointer lets the pointer attach to
   whichever claim the reader happens to check.
3. **RETRACTED POINTERS.** A pointer on the withdrawn list appears only where it is named as wrong.
"""
from __future__ import annotations

import re

PTR = re.compile(r"PMID\s*\d{6,9}|10\.\d{4,9}/\S+", re.I)
PER_DAY = re.compile(r"(\d+(?:\.\d+)?)\s*/\s*day", re.I)

#: A claim here is a sentence that asserts a quantity. Counting sentences rather than numbers avoids charging a record
#: for the digits inside one claim ("0.3-1.4 uM" is one claim, not two).
_SENTENCE = re.compile(r"[^.;]+[.;]?")
_QUANTITY = re.compile(r"\d+(?:\.\d+)?\s*(?:%|uM|nM|mg/m2|Gy|mg/kg|/\s*day|-fold|days?\b|weeks?\b|of\s+\d+)", re.I)

#: Pointers withdrawn on this line, with what replaced them. A withdrawn pointer may appear only in a record that names
#: it as wrong. Empty is the honest state until one is found; the check is live either way.
WITHDRAWN: dict = {}


def _live_agents():
    """Each agent AS IT APPEARS IN ITS OWN PROGRAMME, keyed by lineage and site.

    Collapsing the four pools into one dictionary is wrong and was the second error in building this check: potency
    itself is compartment-specific here (a CNS variant carries its de-rating in the potency, not only in the access),
    so a single dictionary keyed by name silently keeps whichever compartment was loaded last. Rabacfosadine read
    0.2508 or 0.0830 depending only on iteration order. Checked per programme, the question is well posed."""
    from . import lymphoma_sustained as S
    from .core import lymphoma_grounded as G
    from .core.lymphoma_catalogue import CNS, SYSTEMIC

    out = []
    for (ip, site_label), names in S.REPORTED_PROGRAMME.items():
        comp = CNS if "CNS" in site_label else SYSTEMIC
        pool = {a.name: a for a in G.grounded_agents(comp, ip)}
        for n in names:
            if n in pool:
                out.append(("%s / %s-cell / %s" % (n, ip, "brain" if comp is CNS else "body"), pool[n]))
    return out


def unpinned() -> list:
    """Agents in the reported programme whose POTENCY is not pinned, in its own field, to a paper and a stated rate.

    The quantity checked is the stored potency, deliberately, and not the effective rate. The effective rate is
    potency x duty x access, and ACCESS DIFFERS BY COMPARTMENT -- the same agent has one effective rate in the body and
    another in the brain -- so requiring a field to state "the" effective rate asks it to state a number that is not a
    property of the agent at all. Duty and access are separate fields carrying their own evidence. Getting this wrong
    the first time is what made this check report ten of eleven agents as unpinned on a mix of compartments.
    """
    out = []
    for name, a in _live_agents():
        pe = getattr(a, "potency_evidence", "") or ""
        stated = [float(x) for x in PER_DAY.findall(pe)]
        pinned = bool(PTR.search(pe))
        reconcilable = any(abs(s - a.potency) <= max(0.002, 0.05 * max(s, a.potency)) for s in stated)
        if not (pinned and reconcilable):
            out.append({"agent": name, "potency": round(a.potency, 5),
                        "rates_stated_in_the_field": stated,
                        "has_a_pointer_in_that_field": pinned, "potency_stated_in_that_field": reconcilable})
    return out


#: A sentence that derives a figure from one already in the field is NOT a second claim needing its own pointer. The first
#: version of `bundled()` counted them as claims, so writing the duty division into cyclophosphamide's field -- which is
#: exactly the M.54 repair -- made that field look MORE bundled, not less. A guard that penalises its own repair is wrong.
_DERIVATION = re.compile(r"=|divided by|min\(|x\s*the\s|times the|low end|high end|stored potency|section M\.", re.I)


def bundled() -> list:
    """Fields stating more INDEPENDENT claims than they carry pointers.

    Independent means the sentence asserts a quantity that is not derived from another quantity in the same field."""
    from . import lymphoma_no_gates as NG

    out = []
    for kind, name, obj in NG._records():
        for field in (f for f in dir(obj) if not f.startswith("_")):
            v = getattr(obj, field, None)
            if not isinstance(v, str) or len(v) < 20:
                continue
            claims = [s for s in _SENTENCE.findall(v)
                      if _QUANTITY.search(s) and not _DERIVATION.search(s)]
            ptrs = PTR.findall(v)
            if len(claims) > max(1, len(ptrs)):
                out.append({"record": name, "field": field, "claims": len(claims), "pointers": len(ptrs)})
    return out


def withdrawn_pointers_still_live() -> list:
    """A withdrawn pointer appearing anywhere that does not name it as wrong."""
    from . import lymphoma_no_gates as NG

    out = []
    for ptr, note in WITHDRAWN.items():
        for kind, name, obj in NG._records():
            for field in (f for f in dir(obj) if not f.startswith("_")):
                v = getattr(obj, field, None)
                if isinstance(v, str) and ptr in v and not re.search(r"withdrawn|retracted|superseded|wrong", v, re.I):
                    out.append({"pointer": ptr, "record": name, "field": field, "replaced_by": note})
    return out


def positive_controls() -> dict:
    """The guard must be able to fail. Each case is run through the same objects the checks use."""
    one_claim_one_pointer = "kill 0.075/day from the randomised trial (PMID 34952995)."
    two_claims_one_pointer = "ORR 87% in naive dogs (PMID 32346934); median PFI 122 days; 4.4% fatal pulmonary fibrosis."
    count = lambda t: (len([s for s in _SENTENCE.findall(t) if _QUANTITY.search(s) and not _DERIVATION.search(s)]),
                       len(PTR.findall(t)))
    a, b = count(one_claim_one_pointer), count(two_claims_one_pointer)
    return {"a_field_with_one_claim_and_one_pointer_is_clean": a[0] <= max(1, a[1]),
            "a_field_with_three_claims_and_one_pointer_is_flagged": b[0] > max(1, b[1]),
            "a_rate_with_no_pointer_is_flagged": not bool(PTR.search("TRANSFER-OUTCOME: 0.12 /day at CSF access 1.0.")),
            "a_doi_counts_as_a_pointer": bool(PTR.search("doi 10.1111/vco.12752")),
            "a_derivation_of_a_pointed_figure_is_not_a_second_claim": count(
                "kill 0.075/day from the trial (PMID 34952995). STORED POTENCY 0.2508/day = 0.075 divided by the duty 0.30."
            )[0] <= 1}
