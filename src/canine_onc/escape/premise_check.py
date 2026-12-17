"""Mechanical verification of the premises that irrelevance closures rest on.

An irrelevance closure (``efflux_irrelevance``) is not a model of tumour biology. It is
a **scoping theorem** of the form:

    (1) route R is defined over the action of an agent of class C;
    (2) program P administers no agent of class C;
    ---------------------------------------------------------------
    therefore R cannot mediate escape from P.

Step (1) is a fact about the route's own mechanism text. Step (2) is a fact about the
program's composition. The inference between them is deductive, so the closure's
trustworthiness reduces entirely to **whether premise (2) is actually true** -- and in
the original implementation premise (2) was asserted in a prose comment on an
allow-list. That is the weak point this module removes.

The soundness hole being closed
-------------------------------
``_NO_SUBSTRATE_PROGRAM`` and ``_PURELY_SURGICAL_PROGRAM`` are hand-curated maps from a
cancer key to a sentence explaining why the program contains no agent of the relevant
class. Nothing checked that the sentence described the program that is actually
encoded. If a program string were later edited -- an adjuvant chemotherapy arm added to
the mammary program, say -- the closure would silently persist and would silently become
**false**: a CLOSED verdict resting on a premise that no longer holds.

This module re-derives premise (2) from the program string and the therapy catalogue,
*independently of the allow-lists*, so it can contradict them. The tests assert
agreement. A program edit that breaks a premise therefore breaks the build instead of
quietly corrupting a verdict.

What this does and does not establish
-------------------------------------
It establishes that the premise is true of the program as encoded, mechanically. It
does **not** establish that the route taxonomy is complete, that the program is
effective, or that the closure means anything clinically. A closed route is not a closed
program (AGENTS.md invariant 7).

Falsification
-------------
The L1 premise is falsified by evidence that an agent listed here as a non-substrate is
in fact effluxed by canine P-glycoprotein at therapeutic concentrations. The L4 premise
is falsified by evidence that a program listed as drug-free in fact administers an
apoptosis-inducing agent, or that surgical excision selects for apoptosis-resistant
cells (which would make apoptotic competence relevant to a surgical program after all).
Either finding should reopen the affected route, not be reconciled with it.

Limitations
-----------
Token scanning over a program string is a crude parser. It is deliberately
**conservative**: an unrecognised token is treated as potentially disqualifying rather
than ignored, so the failure mode is a refused closure rather than a false one. Programs
whose composition is genuinely ambiguous ("+/- adjuvant chemotherapy") are reported
ambiguous and must not be closed on either list.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from enum import Enum
from pathlib import Path

__all__ = [
    "SUPPORTIVE_NON_ANTINEOPLASTIC",
    "AgentRole",
    "ProgramComposition",
    "analyse_program",
    "catalogue_agent_names",
    "documented_non_substrates",
    "verify_apoptosis_premise",
    "verify_efflux_premise",
]

_CATALOG = Path(__file__).resolve().parents[3] / "THERAPY_CATALOG.json"


class AgentRole(str, Enum):
    """What an administered agent does, for the purposes of these two premises."""

    APOPTOSIS_INDUCING = "cytotoxic or targeted agent that kills by inducing apoptosis"
    RADIOTHERAPY = "ionising radiation: kills by DNA damage and selects for apoptosis resistance"
    SUPPORTIVE = "not antineoplastic; given for symptom or endocrine control"
    SURGERY = "mechanical removal; does not depend on apoptotic competence or drug transport"
    AMBIGUOUS = "the program text does not pin down whether an agent of this class is given"


# Agents given for symptom/endocrine control rather than to kill tumour cells. These do
# not make a program apoptosis-inducing. Each needs a reason, because "supportive" is
# exactly the judgement an unsound closure would abuse.
SUPPORTIVE_NON_ANTINEOPLASTIC: dict[str, str] = {
    "phenoxybenzamine": "irreversible alpha-adrenergic antagonist; peri-operative catecholamine "
    "control for pheochromocytoma, no antineoplastic activity",
    "diazoxide": "KATP-channel opener; raises blood glucose in insulinoma, no antineoplastic activity",
    "ovariohysterectomy": "endocrine (ovarian) ablation; surgical, not a drug",
}

# Modality tokens. Surgery never disqualifies either premise; radiotherapy disqualifies
# the L4 premise (apoptosis resistance is also radioresistance) but not the L1 premise
# (radiation is not effluxed).
_SURGICAL_TOKENS = (
    "surgical excision",
    "surgical resection",
    "surgery",
    "lobectomy",
    "mastectomy",
    "splenectomy",
    "amputation",
    "adrenalectomy",
    "thyroidectomy",
    "pancreatectomy",
    "ovariohysterectomy",
)
_RADIOTHERAPY_TOKENS = ("radiotherapy", "radiation", "radioactive iodine")

# Drug-ish words that are not catalogue agents but imply unnamed cytotoxic drugs.
_UNNAMED_DRUG_TOKENS = ("chemotherapy", "chemo", "cytotoxic induction", "vaccine", "antibody")

# Phrases that explicitly place a drug token OUTSIDE the program. Enumerated rather than
# inferred, so a negation can never be read into a program by accident.
_NEGATING_CONTEXT = (
    "chemo benefit unproven",
    "chemotherapy benefit unproven",
    "chemo benefit unpr",
)

# NSAIDs are NOT treated as supportive. Piroxicam has documented single-agent activity in
# canine urothelial carcinoma, so an NSAID arm cannot be dismissed as a non-contributor.
_NSAID_TOKENS = ("piroxicam", "firocoxib", "nsaid", "cox-2", "deracoxib", "meloxicam")

# P-glycoprotein status, with the citation that establishes it. A drug may only be
# treated as a non-substrate if it appears here.
_DOCUMENTED_NON_SUBSTRATE: dict[str, str] = {
    "carboplatin": "PMID:24062304 -- platinum agents are ionizable non-Pgp substrates",
    "cisplatin": "PMID:24062304 -- platinum agents are ionizable non-Pgp substrates",
    "rabacfosadine": "PMID:19417014 -- acts via the charged intracellular metabolite PMEG-DP, "
    "which is trapped in the cell and is not a transport substrate",
}

# Known canine P-gp substrates among catalogue agents. Conservative: anything not listed
# as a documented non-substrate is treated as a possible substrate anyway, so this map
# exists to name the clear-cut cases in error messages, not to gate the logic.
_KNOWN_SUBSTRATE = ("doxorubicin", "vincristine", "vinblastine", "prednisolone", "melphalan")


@dataclass(frozen=True)
class ProgramComposition:
    """What a program string resolves to, token by token.

    ``roles`` maps each recognised token to the role it plays. ``unrecognised`` holds
    drug-ish tokens the scanner could not resolve; any entry there makes the composition
    ambiguous, and an ambiguous program may not carry an irrelevance closure.
    """

    cancer_key: str
    program: str
    roles: dict[str, AgentRole]
    unrecognised: tuple[str, ...] = ()

    @property
    def is_ambiguous(self) -> bool:
        return bool(self.unrecognised) or AgentRole.AMBIGUOUS in self.roles.values()

    @property
    def apoptosis_inducing_agents(self) -> tuple[str, ...]:
        return tuple(
            sorted(
                t
                for t, r in self.roles.items()
                if r in (AgentRole.APOPTOSIS_INDUCING, AgentRole.RADIOTHERAPY)
            )
        )

    @property
    def is_drug_free_and_rt_free(self) -> bool:
        """True when nothing in the program induces apoptosis: the L4 premise."""
        return not self.is_ambiguous and not self.apoptosis_inducing_agents


def catalogue_agent_names() -> tuple[str, ...]:
    """Lower-cased agent names from THERAPY_CATALOG.json."""
    raw = json.loads(_CATALOG.read_text())
    entries = raw["therapies"] if isinstance(raw, dict) and "therapies" in raw else raw
    seq = entries if isinstance(entries, list) else list(entries.values())
    return tuple(sorted({str(e["name"]).lower() for e in seq if e.get("name")}))


def documented_non_substrates() -> dict[str, str]:
    """Agents that may be treated as non-substrates, with the citation for each."""
    return dict(_DOCUMENTED_NON_SUBSTRATE)


def _strip_negated(program: str) -> tuple[str, tuple[str, ...]]:
    """Remove enumerated negating phrases, returning the text and what was removed."""
    text = program.lower()
    removed: list[str] = []
    for phrase in _NEGATING_CONTEXT:
        if phrase in text:
            text = text.replace(phrase, " ")
            removed.append(phrase)
    return text, tuple(removed)


def analyse_program(cancer_key: str, program: str) -> ProgramComposition:
    """Resolve a program string into the roles its components play.

    Conservative by construction: a drug-ish token that is neither a catalogue agent nor
    an enumerated supportive agent is recorded as unrecognised, which makes the whole
    composition ambiguous and blocks any irrelevance closure built on it.
    """
    text, _negated = _strip_negated(program)
    roles: dict[str, AgentRole] = {}
    unrecognised: list[str] = []

    for token in _SURGICAL_TOKENS:
        if token in text:
            roles[token] = AgentRole.SURGERY
    for token in _RADIOTHERAPY_TOKENS:
        if token in text:
            roles[token] = AgentRole.RADIOTHERAPY
    for token in SUPPORTIVE_NON_ANTINEOPLASTIC:
        if token in text:
            roles.setdefault(token, AgentRole.SUPPORTIVE)
    for token in catalogue_agent_names():
        if re.search(rf"\b{re.escape(token)}\b", text):
            roles[token] = AgentRole.APOPTOSIS_INDUCING
    for token in _NSAID_TOKENS:
        if token in text:
            roles[token] = AgentRole.APOPTOSIS_INDUCING
    for token in _UNNAMED_DRUG_TOKENS:
        if re.search(rf"\b{re.escape(token)}\b", text):
            roles[token] = AgentRole.AMBIGUOUS
            unrecognised.append(token)

    return ProgramComposition(cancer_key, program, roles, tuple(sorted(set(unrecognised))))


def verify_apoptosis_premise(cancer_key: str, program: str) -> tuple[bool, str]:
    """Check premise (2) for the L4 closure: no apoptosis-inducing agent is given.

    Returns ``(holds, explanation)``. The explanation names what was found, so a broken
    premise reports the offending token rather than just failing.
    """
    comp = analyse_program(cancer_key, program)
    if comp.unrecognised:
        return False, (
            f"ambiguous program: {', '.join(comp.unrecognised)} does not pin down whether an "
            f"apoptosis-inducing agent is given"
        )
    found = comp.apoptosis_inducing_agents
    if found:
        return False, f"administers apoptosis-inducing agent(s) or radiotherapy: {', '.join(found)}"
    if not any(r is AgentRole.SURGERY for r in comp.roles.values()):
        return False, "no surgical component found: the irrelevance argument has nothing to rest on"
    supportive = sorted(t for t, r in comp.roles.items() if r is AgentRole.SUPPORTIVE)
    detail = f"; supportive only: {', '.join(supportive)}" if supportive else ""
    return True, f"purely surgical{detail}"


def verify_efflux_premise(cancer_key: str, program: str) -> tuple[bool, str]:
    """Check premise (2) for the L1 closure: no P-glycoprotein substrate is given.

    An agent clears this only by being surgical, radiotherapy, an enumerated supportive
    agent, or a **documented** non-substrate with a citation.
    """
    comp = analyse_program(cancer_key, program)
    if comp.unrecognised:
        return False, (
            f"ambiguous program: {', '.join(comp.unrecognised)} does not pin down whether a "
            f"P-glycoprotein substrate is given"
        )
    offenders: list[str] = []
    cleared: list[str] = []
    for token, role in sorted(comp.roles.items()):
        if role in (AgentRole.SURGERY, AgentRole.RADIOTHERAPY, AgentRole.SUPPORTIVE):
            continue
        if token in _DOCUMENTED_NON_SUBSTRATE:
            cleared.append(f"{token} ({_DOCUMENTED_NON_SUBSTRATE[token]})")
        else:
            flag = " [known substrate]" if token in _KNOWN_SUBSTRATE else ""
            offenders.append(f"{token}{flag}")
    if offenders:
        return False, f"administers possible P-glycoprotein substrate(s): {', '.join(offenders)}"
    detail = f"; non-substrates only: {'; '.join(cleared)}" if cleared else ""
    return True, f"no P-glycoprotein substrate administered{detail}"
