"""TWO TOXICITY TABLES, KEYED DIFFERENTLY, AND NOTHING COMPARED THEM.

Relayed from the lymph node line, whose pinning guard passed clean while its solver consumed a
kill rate three times the one its record stated, because the guard and the solver read DIFFERENT
COLLECTIONS. The check it asks for is: name every collection the model reads, and assert the audit
reads the SAME OBJECT the solver does, not a parallel one.

WHAT THE CHECK FOUND HERE. This line has two toxicity collections.

  `core.toxicity.PROFILES`   - `budget_fraction`, a share of an organ's tolerable burden at full
                               dose, set as an ORDINAL JUDGEMENT. 26 agents.
  `core.survivable.LOADS`    - a grade 3+ EVENT RATE with its own source and `backing` field,
                               converted on draw by load = ln(1-p)/ln(1-1/3). 10 agents.

They are the same quantity in different units, so they CAN be compared, and no code compared them.
Seven agents are in both, under DIFFERENT NAMES in each ("paxalisib 60 mg" against "paxalisib",
"RGN3067" against "brain-penetrant microtubule agent"), which is why no collision ever surfaced:
nothing keyed by name could notice. Every one of the seven disagrees, by 0.50x to 5.00x.

AND THE AUDIT LAYER GRADES THE WRONG ONE. `standard_audit.GRADES` carries exactly one toxicity
entry, `core.toxicity.PROFILES`, graded ASSUMED / FLAGGED_UNCITED with the note that "every
'inside the toxicity budget' statement is therefore a statement about those judgements". That was
true when it was written and is now false in both directions: every CURRENT verdict on this line
passes through `survivable.LOADS`, which the audit has never graded at all, and five modules still
consume PROFILES. So the audit's one toxicity grade is attached to a collection the gate does not
read, and the collection the gate does read is ungraded. Nothing is fabricated in either; the
record and the verdict simply disagree about which number is in force.

WHICH DIRECTION IT RUNS. Not uniformly flattering, which is why it survived: PROFILES is the
STRICTER table for the two agents with no safety data at all, and the LOOSER one for the two whose
rates are measured and large. The loose direction is the live defect, because PROFILES would admit
to a combination an agent that LOADS forbids on its own (niraparib alone draws a marrow load above
1.0, i.e. the whole organ budget, against PROFILES' 0.50).

THE REPAIR is not to reconcile the numbers, which would discard a measurement in favour of a
judgement or the reverse. It is (a) to make the disagreements an EXPLICIT list with a reason each,
so a new one cannot appear quietly, (b) to record which modules consume which collection, and (c)
to state that the derived table is the one in force wherever both exist.
"""

from __future__ import annotations

from . import survivable as sv
from . import toxicity as tox

#: The same agent under its key in each collection. Built by hand because the keys differ: one
#: table names the dose ("abemaciclib 150 mg BID"), the other the class ("abemaciclib (CDK4/6,
#: brain-penetrant)"). The pairing itself is the thing no code could infer.
THE_SAME_AGENT: dict[str, str] = {
    "anti-PD-1 (gilvetmab)": "anti-PD-1 (gilvetmab)",
    "liposomal clodronate": "liposomal clodronate",
    "paxalisib 60 mg": "paxalisib",
    "niraparib, individualised dose": "niraparib (PARP)",
    "abemaciclib 150 mg BID": "abemaciclib (CDK4/6, brain-penetrant)",
    "PRMT5 inhibitor (TNG456)": "PRMT5 inhibitor (MTA-cooperative)",
    "RGN3067": "brain-penetrant microtubule agent",
}

#: Every disagreement, with the reason and which table is in force. A pair NOT on this list must
#: agree within TOLERANCE or the suite fails, so a newly added agent cannot disagree silently.
TOLERANCE = 0.02

KNOWN_DISAGREEMENTS: dict[tuple[str, str], str] = {
    ("liposomal clodronate", "HEPATIC"):
        "5.00x. DERIVED IS STRICTER AND IS IN FORCE. No grade 3+ hepatic rate is published for this "
        "agent or for intravenous liposomal clodronate in any species, so the derived table charges "
        "it at the BUDGET CEILING (rate 1/3, load 1.0) and labels the row a class assumption; the "
        "judgement table set 0.20. An agent with no safety figure cannot be the cheapest thing in "
        "the programme, which is what 0.20 made it.",
    ("niraparib, individualised dose", "MARROW"):
        "2.20x, AND THIS IS THE LIVE ONE. The derived table reads the ZEJULA/PRIMA individualised "
        "starting dose directly: grade 3+ thrombocytopenia 23.0-48.9%, which converts to a load "
        "ABOVE 1.0 - the drug alone exceeds the whole marrow budget. The judgement table's 0.50 "
        "would admit it to a combination. MEASURED IN PEOPLE BEATS ORDINAL, so the derived value "
        "is in force and niraparib stays a reserve agent, never concurrent.",
    ("niraparib, individualised dose", "SKIN_VASCULAR"):
        "0.76x, immaterial: both sit far below any organ total and nothing in the programme shares "
        "that axis. Recorded so the pair is not read as agreeing.",
    ("anti-PD-1 (gilvetmab)", "IMMUNE_MEDIATED"):
        "0.50x, judgement stricter. The derived value is 3 serious events in 51 DOGS of this very "
        "drug (PMID 42247661) - the best-provenanced row in either table, measured in the species "
        "and the product. It is in force even though it is the more generous of the two.",
    ("paxalisib 60 mg", "METABOLIC"): "0.87x, inside the noise of an ordinal scale. Derived in force.",
    ("abemaciclib 150 mg BID", "MARROW"): "1.13x, same. Derived in force.",
    ("abemaciclib 150 mg BID", "GI"): "0.69x, same. Derived in force.",
    ("PRMT5 inhibitor (TNG456)", "MARROW"): "1.28x, same. Derived in force.",
    ("RGN3067", "PERIPHERAL_NERVE"):
        "0.53x, judgement stricter, and BOTH are guesses: no safety study of this compound exists "
        "in any species. The derived row sweeps 0-1/3 as a labelled class assumption with no "
        "dose-reduction credit, which is the form this project's instructions require, so it is in "
        "force. It is also why the forward-looking programme fails 96.8% of draws on marrow: the "
        "judgement table had been quietly carrying it at a number nobody measured.",
    ("RGN3067", "MARROW"): "1.80x, same reason as the nerve axis. Derived in force.",
}

def who_reads_what() -> dict[str, tuple[str, ...]]:
    """DERIVED, not stored. Which modules actually read each collection, read off the imports and
    attribute accesses rather than recorded by hand.

    *** WRITTEN 2027-01-02 BECAUSE THE STORED MAP BELOW HAD ROTTED AND THE ROT REVERSED ITS OWN
    CONCLUSION. *** The map said PROFILES belongs to "the durability and audit layers" and LOADS to
    "EVERY CURRENT VERDICT". That distinction is what this module exists to state, and it is no longer
    true: `the_verdicts_as_theorems` -- THE LAYER THIS LINE'S VERDICTS ARE COMPUTED IN -- now reads
    BOTH. The map also still names `maintenance_durability`, `standard_audit` and `target_resynthesis`,
    none of which reads either collection any more, and omits `every_item_in_exactly_one_list`,
    `re_read_the_gate` and `sites`.

    THE GENERAL POINT, WHICH IS WHY THIS IS DERIVED AND NOT CORRECTED IN PLACE: this module already
    guards its NUMBERS against rot -- `stale_entries()` fails if a recorded disagreement stops
    disagreeing -- AND IT GUARDED ITS MAP WITH NOTHING. A record kept to prevent a confusion is only as
    good as the thing that keeps it current, and a hand-written consumption map is exactly the kind of
    record that goes stale silently while the suite stays green.
    """
    import ast
    import pathlib

    core = pathlib.Path(__file__).resolve().parent
    wanted = {"toxicity": "PROFILES", "survivable": "LOADS"}
    found: dict[str, set[str]] = {f"core.{m}.{c}": set() for m, c in wanted.items()}
    for path in sorted(core.glob("*.py")):
        if path.name == pathlib.Path(__file__).name:
            continue
        aliases: dict[str, str] = {}
        tree = ast.parse(path.read_text())
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and node.level == 1:
                for a in node.names:
                    if a.name in wanted:
                        aliases[a.asname or a.name] = a.name
        for node in ast.walk(tree):
            if (isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name)
                    and aliases.get(node.value.id)
                    and node.attr == wanted[aliases[node.value.id]]):
                found[f"core.{aliases[node.value.id]}.{wanted[aliases[node.value.id]]}"].add(path.stem)
    return {k: tuple(sorted(v)) for k, v in found.items()}


#: THE STORED MAP, KEPT ONLY AS THE SUPERSEDED RECORD. Do not read it for the answer; call
#: who_reads_what(). Its last line was the point of writing it down and is now the part that is wrong.
WHO_READS_WHAT = {
    "core.survivable.LOADS": (
        "survivable, sites, buildable, independent_mechanism, derived_rates, delivery_budget, "
        "optimise, target_resynthesis - i.e. EVERY CURRENT VERDICT AND THE WHOLE-COURSE GATE"),
    "core.toxicity.PROFILES": (
        "durable_regimen, microtubule_route, breed_wide_durability, genotype_tiered_durability, "
        "maintenance_durability, standard_audit - the durability and audit layers"),
    "*** STALE AS OF 2027-01-02, SEE who_reads_what() ***": (
        "The split above is no longer the split: the_verdicts_as_theorems reads BOTH collections, so "
        "PROFILES is not confined to the durability layers and a figure taken from it can reach a "
        "verdict. maintenance_durability, standard_audit and target_resynthesis read neither any more."),
    "the fault": (
        "standard_audit.GRADES grades PROFILES and not LOADS, so the audit's only toxicity grade "
        "describes a collection no current verdict reads, and the collection every current verdict "
        "does read is ungraded."),
}


def _organ_fraction(profile, organ) -> float | None:
    """The judgement table's share for this organ, primary or secondary axis, else None."""
    if profile.axis == organ:
        return profile.budget_fraction
    if profile.secondary_axis == organ:
        return profile.secondary_fraction
    return None


def compare() -> list[dict]:
    """Every agent in both collections, derived load against judgement fraction, per organ."""
    rows = []
    for derived_key, judgement_key in THE_SAME_AGENT.items():
        if derived_key not in sv.LOADS or judgement_key not in tox.PROFILES:
            raise KeyError(f"THE_SAME_AGENT names a key absent from its table: "
                           f"{derived_key!r} / {judgement_key!r}")
        profile = tox.PROFILES[judgement_key]
        for load in sv.LOADS[derived_key]:
            fraction = _organ_fraction(profile, load.organ)
            if fraction is None:
                continue
            central = sv.load_from_rate((load.low + load.high) / 2.0)
            rows.append({
                "agent": derived_key,
                "also_known_as": judgement_key,
                "organ": load.organ.name,
                "derived_load": central,
                "judgement_fraction": fraction,
                "ratio": central / fraction if fraction else float("inf"),
                "agrees": abs(central - fraction) <= TOLERANCE,
                "backing": load.backing,
                "reason": KNOWN_DISAGREEMENTS.get((derived_key, load.organ.name)),
            })
    return rows


def unlisted_disagreements() -> list[dict]:
    """Disagreements with no entry in KNOWN_DISAGREEMENTS. Must be empty."""
    return [r for r in compare() if not r["agrees"] and r["reason"] is None]


def stale_entries() -> list[tuple[str, str]]:
    """Entries in KNOWN_DISAGREEMENTS that no longer disagree, so the list cannot rot."""
    live = {(r["agent"], r["organ"]) for r in compare() if not r["agrees"]}
    return sorted(set(KNOWN_DISAGREEMENTS) - live)


def summary() -> dict:
    rows = compare()
    worst = max(rows, key=lambda r: max(r["ratio"], 1.0 / r["ratio"] if r["ratio"] else 0.0))
    return {
        "agents_in_both": len(THE_SAME_AGENT),
        "organ_rows_compared": len(rows),
        "rows_that_agree": sum(1 for r in rows if r["agrees"]),
        "worst": (worst["agent"], worst["organ"], round(worst["ratio"], 2)),
        "unlisted": unlisted_disagreements(),
        "stale": stale_entries(),
        "in_force": "core.survivable.LOADS wherever both exist, because its rows carry a rate, a "
                    "source and a backing field and the judgement table carries an ordinal.",
    }
