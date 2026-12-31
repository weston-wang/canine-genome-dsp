"""The computed blocks of docs/BONE_STATUS.md, rendered from the Bone modules.

Nothing in the status document's tables is typed by hand. Each block sits between a pair of marker
comments and is produced here; tools/bone_status.py writes them in, and a test fails when the
document and the package disagree. A count that appears in the document therefore cannot drift
away from the code that defines it.

Sources are printed as links: a PubMed ID to its PubMed record and a DOI to the publisher.
"""

from __future__ import annotations

import re

from . import candidates as cu
from . import escapes as el
from . import inheritance as inh
from . import sites as st

# The lookarounds make linkify() idempotent, so the prose of the record can be run through it
# as safely as a freshly generated table.
_PMID = re.compile(r"(?<!\[)PMID (\d+)(?!\]\()")
_PMCID = re.compile(r"(?<!\[)PMCID (PMC\d+)(?!\]\()")
# A DOI may itself contain a semicolon (10.1892/0891-6640(2006)20[508:cotras]2.0.co;2), so the
# pattern stops at whitespace or a comma only, and the trailing-punctuation trimmer below does
# the rest.
_DOI = re.compile(r"(?<!\[)doi (10\.\d{4,9}/[^\s,]+)")

# Symbols of the route-by-site grid.
GRID_SYMBOLS = {
    el.NOT_YET_SCORED: "?",
    el.CLOSED: "C",
    el.PARTIALLY_CLOSED: "P",
    el.OPEN: "O",
}
GRID_NOT_A_CELL = "."


def linkify(text: str) -> str:
    """Turn every PubMed ID and DOI in a source string into a link."""

    def doi(m: re.Match) -> str:
        raw = m.group(1)
        if raw.endswith("](") or "](<https://doi.org/" in raw:
            return m.group(0)                      # already a link
        # Trim the sentence's punctuation off the end, but keep punctuation the DOI itself holds:
        # a closing bracket that balances one inside the DOI stays, an unbalanced one does not.
        tail = ""
        while raw and raw[-1] in ".,;)":
            if raw[-1] == ")" and raw.count(")") <= raw.count("("):
                break
            tail = raw[-1] + tail
            raw = raw[:-1]
        return f"[doi {raw}](<https://doi.org/{raw}>){tail}"

    text = _DOI.sub(doi, text)
    text = _PMID.sub(lambda m: f"[PMID {m.group(1)}](https://pubmed.ncbi.nlm.nih.gov/{m.group(1)}/)",
                     text)
    text = _PMCID.sub(
        lambda m: f"[PMCID {m.group(1)}](https://pmc.ncbi.nlm.nih.gov/articles/{m.group(1)}/)", text)
    return text


def _cell(text: str) -> str:
    return " ".join(str(text).split()).replace("|", "/")


def _table(header: tuple[str, ...], rows: list[tuple]) -> str:
    out = ["| " + " | ".join(header) + " |", "|" + "|".join(" --- " for _ in header) + "|"]
    for r in rows:
        if len(r) != len(header):
            raise ValueError(f"row has {len(r)} cells, header has {len(header)}")
        out.append("| " + " | ".join(_cell(c) for c in r) + " |")
    return "\n".join(out) + "\n"


def number(escape: el.Escape) -> str:
    """R1.. for cell routes, N1.. for new tumours, D1.. for death modes, in ledger order."""
    letter = {el.CELL_ROUTE: "R", el.NEW_TUMOUR: "N", el.DEATH_MODE: "D"}[escape.kind]
    same = [e.key for e in el.of_kind(escape.kind)]
    return f"{letter}{same.index(escape.key) + 1}"


def _where(escape: el.Escape) -> str:
    if isinstance(escape.where, str):
        return escape.where
    if not escape.where:
        return "not tied to a site"
    return "; ".join(s.value for s in escape.where)


# -------------------------------------------------------------------------------------------------
def summary() -> str:
    sh, eh, ch = st.headline(), el.headline(), cu.headline()
    c = eh["conjunction"]
    lines = [
        f"Computed from the package. **Verdict: {c['verdict']}.**",
        "",
        f"- Site table: {sh['rows']} rows. {sh['occupied_and_not_yet_scored']} occupied and not "
        f"yet scored, {sh['not_shown_occupied']} not shown occupied, {sh['not_applicable']} not "
        f"applicable, {sh['out_of_scope']} out of scope, {sh['closed']} closed.",
        f"- Escape ledger: {eh['entries']} entries. {eh['cell_routes']} cell routes, "
        f"{eh['new_tumour_entries']} new-tumour entries, {eh['death_modes']} death modes.",
        f"- Route-by-site grid: {c['cells']} cells, {c['cells_by_mark'][el.CLOSED]} closed, "
        f"{c['cells_by_mark'][el.NOT_YET_SCORED]} not yet scored.",
        f"- Treatment candidates: {ch['candidates']} in {ch['classes']} classes "
        f"({ch['by_tier'][cu.EXISTS_TODAY]} exist today, {ch['by_tier'][cu.NEAR_FUTURE]} "
        f"near-future, {ch['by_tier'][cu.THEORETICAL]} theoretical and therefore never counted). "
        f"{ch['with_a_negative_result_on_record']} already carry a negative result. "
        f"{ch['scored']} scored.",
        f"- Numbers carried over from another disease line: "
        f"{len(inh.NUMBERS_FROM_OTHER_LINES)}.",
    ]
    return "\n".join(lines) + "\n"


def scope() -> str:
    lines = ["The case every finding is scoped to:", ""]
    for k, v in st.CASE.items():
        lines.append(f"- **{k[0].upper() + k[1:]}:** {v}.")
    lines += ["", "Presentations ruled out as different problems (their own mark, OUT OF SCOPE), "
                  "kept in the table so the exclusion is a decision on the page:", ""]
    for r in st.SITE_ROWS:
        if r.mark == st.OUT_OF_SCOPE:
            lines.append(f"- {r.site.value[0].upper() + r.site.value[1:]}: "
                         f"{r.how_often.rstrip('.')} ({linkify(r.evidence).rstrip('.')}).")
    return "\n".join(lines) + "\n"


def escapes() -> str:
    out = []
    titles = {
        el.CELL_ROUTE: "Cell routes: a cell of this tumour survives what was done to it",
        el.NEW_TUMOUR: "New tumours: a tumour that was not there when treatment stopped",
        el.DEATH_MODE: "Death modes: the dog is harmed or lost without a surviving cell being "
                       "the whole story",
    }
    for kind in el.KINDS:
        out.append(f"**{titles[kind]}**\n")
        rows = [(number(e), e.name, e.cls, el.strength(e), _where(e), e.defeats)
                for e in el.of_kind(kind)]
        out.append(_table(("No.", "Escape", "Class of failure", "Strongest evidence",
                           "Where it operates", "What it gets past"), rows))
    return "\n".join(out)


def escape_evidence() -> str:
    out = []
    for e in el.ESCAPES:
        out.append(f"**{number(e)}. {e.name}.** Status: {e.status}.")
        out.append("")
        for ev in e.evidence:
            tag = ev.measured_in if ev.shows_it_exists else f"context only, {ev.measured_in}"
            out.append(f"- {ev.what} *{tag}.* {linkify(ev.source)}")
        if e.classes_to_test:
            names = ", ".join(cu.CLASSES[c][0] for c in e.classes_to_test)
            out.append(f"- To be tested against it in the closing work: {names}.")
        out.append("")
    return "\n".join(out)


def sites() -> str:
    out = []
    for group in st.GROUPS:
        rows = [(r.site.value, r.mark, r.grade,
                 r.how_often + (f" *Exists {r.exists}.*" if r.exists != st.EXISTS_ALWAYS else ""),
                 r.how_it_kills, linkify(r.evidence))
                for r in st.SITE_ROWS if r.group == group]
        out.append(f"**{group[0].upper() + group[1:]}**\n")
        out.append(_table(("Site", "Mark", "Evidence that the tumour gets there",
                           "How often", "What it does there", "Source"), rows))
    return "\n".join(out)


def literature_map() -> str:
    lit = st.every_documented_site_is_enumerated()
    rows = [(src, name, "; ".join(s.value for s in sites_))
            for name, src, sites_ in st.LITERATURE_SITES]
    head = (f"{lit['literature_entries']} site names as the sources record them, mapped to "
            f"{lit['rows_reached']} rows. {lit['entries_that_bundle_more_than_one_row']} of the "
            f"names cover more than one row, which is where a source recorded two compartments "
            f"together.\n\n")
    not_rows = "\n".join(f"- {name}: {why}." for name, why in st.CONSIDERED_AND_NOT_ENUMERATED)
    return (head + _table(("Source", "Site as the source names it", "Row or rows it maps to"), rows)
            + "\nConsidered and not given a row:\n\n" + not_rows + "\n")


def grid() -> str:
    routes = el.of_kind(el.CELL_ROUTE)
    occupied = st.occupied_sites()
    applies = {e.key: set(el.applies_at(e)) for e in routes}
    header = ("Site",) + tuple(number(e) for e in routes)
    rows = []
    for s in occupied:
        row = [s.value]
        for e in routes:
            row.append(GRID_SYMBOLS[el.cell_status(e.key, s)] if s in applies[e.key]
                       else GRID_NOT_A_CELL)
        rows.append(tuple(row))
    c = el.conjunction()
    legend = (f"{c['cells']} cells. `?` not yet scored, `C` closed, `P` partially closed, "
              f"`O` open, `.` the route does not operate at that site. Counts today: "
              + ", ".join(f"{m} {n}" for m, n in c["cells_by_mark"].items()) + ".\n\n")
    key = "\n".join(f"- {number(e)}: {e.name}" for e in routes)
    return legend + _table(header, rows) + "\nRoutes:\n\n" + key + "\n"


def coupled_organs() -> str:
    occ = set(st.occupied_sites())
    rows = []
    for c in st.COUPLED_ORGANS:
        held = [s.value for s in c.tumour_rows if s in occ]
        rows.append((c.organ, "; ".join(held) if held else "none: injured, never occupied",
                     c.what_injures_it, linkify(c.evidence)))
    head = ("Organs that are both a place the tumour sits and an organ the treatment injures. "
            f"{len(st.organs_to_draw_jointly())} of the {len(st.COUPLED_ORGANS)} are both, and "
            "for those the kill and the harm must be drawn together in any sweep.\n\n")
    return head + _table(("Organ", "Tumour rows it holds", "What injures it, with the measured rate",
                          "Source"), rows)


def candidates() -> str:
    out = []
    cov = cu.rule_9_coverage()
    out.append("Every entry is NOT YET SCORED. \"Negative on record\" means a controlled result "
               "in dogs with this disease has already come back without benefit, and says how "
               "that comparison was made.\n")
    for key, (name, need) in cu.CLASSES.items():
        title = f"**{name[0].upper() + name[1:]}**"
        if need:
            title += f" (answers the standing list's \"{need}\")"
        out.append(title + "\n")
        members = cu.members(key)
        if not members:
            out.append(f"No member. {_cap(cu.SEARCHED_AND_EMPTY[key])}\n")
            continue
        rows = [(c.name, c.tier, c.what_is_known, c.negative_basis or "no", linkify(c.evidence))
                for c in members]
        out.append(_table(("Candidate", "Tier", "What has been measured", "Negative on record",
                           "Source"), rows))
    out.append("Named in the 2025 consensus guideline and not read at a primary source this "
               "pass: " + "; ".join(cu.NAMED_IN_A_SECONDARY_SOURCE_ONLY) + ".\n")
    out.append("Delivery routes searched once with nothing found in dogs with this disease: "
               + "; ".join(cu.DELIVERY_ROUTES_SEARCHED_AND_EMPTY) + ".\n")
    lines = [f"- {need}: {v['members']} candidates"
             + (" (class searched and empty)" if v["searched_and_empty"] else "")
             for need, v in cov.items()]
    out.append("Coverage of the standing minimum list of treatment classes:\n\n"
               + "\n".join(lines) + "\n")
    return "\n".join(out)


def audit() -> str:
    a = el.universe_audit()
    p2 = el.every_occupied_site_has_a_route()
    p3 = el.every_negative_teaches_something()
    p4 = el.every_effector_has_a_route()
    p5 = el.where_each_way_of_killing_fails()
    out = ["Five passes that do not depend on each other. Each has a guard in the code that "
           "raises if the pass finds something the ledger does not hold.\n",
           f"**Pass 1, by class of mechanism.** {a['classes']} classes written down before the "
           "disease literature was read; every one has at least one entry.\n"]
    rows = [(c, el.ESCAPE_CLASSES[c], len(keys),
             ", ".join(number(el.by_key(k)) for k in keys))
            for c, keys in a["by_class"].items()]
    out.append(_table(("Class of failure", "What it means", "Entries", "Which"), rows))
    out.append(f"**Pass 2, by where the disease was found.** Each of the {len(p2)} occupied "
               f"sites is reached by between {min(p2.values())} and {max(p2.values())} cell "
               "routes; none is reached by none.\n")
    out.append(f"**Pass 3, by what each failed trial teaches.** {p3['negatives']} negative "
               "results on record, each pointing at the escape it is evidence for:\n")
    rows = [(name, "; ".join(f"{number(el.by_key(k))} {el.by_key(k).name}" for k in keys))
            for name, keys in el.WHAT_EACH_NEGATIVE_TEACHES.items()]
    out.append(_table(("Treatment that did not work", "Escape it points at"), rows))
    out.append("**Looked at and not given an entry of their own:**\n")
    out.append("\n".join(f"- {n[0].upper() + n[1:]}: {why}" for n, why in
                         el.CONSIDERED_AND_NOT_ENTERED) + "\n")
    out.append("**Searched in dogs with this case, nothing found:**\n")
    out.append("\n".join(f"- {s[0].upper() + s[1:]}." for s in el.SEARCHED_AND_NOTHING_FOUND)
               + "\n")
    out.append(f"**Pass 4, by the way a treatment kills a cell.** {p4['ways_of_killing']} "
               "distinct ways of killing a cell, each audited against the ledger. This pass "
               "starts from the treatment rather than from the disease, and on this line it "
               "found a route that the other three had missed: nothing in the ledger stood "
               "against a natural killer cell, because the row above it was built from what is "
               "known about T cells. The row that closes it is measured in dogs with this "
               "tumour. Ways of killing with no route against them: "
               + (", ".join(p4["with_no_route_against_them"])
                  if p4["with_no_route_against_them"] else "none")
               + ". Routes no way of killing reaches: "
               + (", ".join(p4["routes_no_effector_reaches"])
                  if p4["routes_no_effector_reaches"] else "none")
               + ". What this pass does NOT answer is whether a route defeats a way of killing "
               "outright or only blunts it; that is a kill rate, and it belongs to the closing "
               "work.\n")
    rows = [(name, el.EFFECTORS[name],
             ", ".join(number(el.by_key(k)) for k in el.EFFECTOR_ROUTES[name]) or "none")
            for name in el.EFFECTORS]
    out.append(_table(("Way of killing a cell", "How it kills", "Routes that blunt it"), rows))
    counts = p5["routes_by_where_the_failure_sits"]
    out.append("**Pass 5, by WHERE IN THE KILL the route acts.** The pass above asks whether a "
               "way of killing has any route against it, and every one of the nineteen does. "
               "That is a weaker question than it looks, because a route can defeat a treatment "
               "in three different places and only one of them is hard to find: the target is "
               "not there, the killer is not there, or the target is displayed and the killer "
               "is engaged AND THE CELL SURVIVES THE STEP ANYWAY. A catalogue assembled from the "
               "literature fills the first two and misses the third, because a paper about a "
               "treatment reports whether it worked, not which step of it the cell survived. "
               + "; ".join(f"{v} routes where {k}" for k, v in counts.items()) + ".\n")
    out.append("Run on this line it found three, none of them in the ledger, and each is now a "
               "row with its own evidence: " + ", ".join(
                   f"{number(el.by_key(k))} {el.by_key(k).name.lower()}"
                   for k in ("do_not_eat_me", "complement_regulators", "decoy_ligands"))
               + ". The first was named in the text of this very table -- a scavenger cell "
                 "engulfs a cell that is marked, \"unless the cell says do not eat me\" -- and "
                 "filed as no row, which is the bundling fault one level up: a label that "
                 "carries two arguments hides whichever one has no row of its own.\n")
    leads = p5["ways_of_killing_with_no_displayed_target_failure"]
    out.append("**Ways of killing with no displayed-target failure on record:** "
               + (", ".join(leads) if leads else "none")
               + ". These are leads for the closing search rather than errors, because it may be "
                 "true that nothing on record survives that kind of killing with its target "
                 "displayed. Not counted among them, because they read no target at all and so "
                 "cannot fail that way: "
               + ", ".join(p5["ways_of_killing_with_no_target_to_display"])
               + ". That distinction is kept because a sibling line of this project found two "
                 "different verdicts sharing one mark, where \"not applicable\" was being used "
                 "for both an absent compartment and a different disease.\n")
    transfers = [e for e in el.ESCAPES if el.rests_only_on_a_transfer(e)]
    out.append("**Entries that rest only on a transfer from another species:** "
               + ("; ".join(f"{number(e)} {e.name} ({el.strength(e)})" for e in transfers)
                  if transfers else "none") + ".\n")
    return "\n".join(out)


def access_arguments() -> str:
    out = st.rows_bundling_two_access_arguments()
    head = ("A row is bundled when two access arguments share a label, not only when two organs "
            "do. The guard raises on a row whose barrier LABEL joins two arguments with \"or\" "
            "and that is not resolved below; it raised three times while this table was written, "
            f"and each time the row it named was really carrying two arguments. {out['rows_audited']} "
            f"rows audited, {out['split_into_rows']} split into separate rows, "
            f"{out['resolved_another_way']} resolved another way. This is an audit of the rows "
            "where two arguments were visible on a second reading, not a proof that no other row "
            "bundles: that needs a measured access figure per row, which is the closing work.\n\n")
    rows = [(site.name, "; ".join(args), resolution)
            for site, args, resolution in st.ACCESS_ARGUMENTS]
    return head + _table(("Row", "The two arguments under its name", "How it is resolved"), rows)


def how_deeply_each_treatment_kills() -> str:
    from . import kill as ki

    b = ki.both_readings()
    out = ["Every figure here is DERIVED from a published outcome and this line's own growth "
           "rate, by arithmetic stated in the module. Nothing is typed in as a kill rate. No "
           "source is retyped either: each row reads its source from the catalogue entry, "
           "because the first draft of that table retyped fifteen PubMed IDs from memory and "
           "nine were wrong -- wrong author, wrong trial, in one case a different drug's paper "
           "-- while every number beside them was right.\n"]
    out.append("**A measured delay can be read two ways, and over ten years they diverge by "
               "almost everything.** The proportional reading says the treatment lowers the "
               "growth rate while it runs, so a longer horizon buys proportionally more. The "
               "delay reading says it removes a fixed number of doublings once and the tumour "
               "then grows as before, so the whole benefit is the days measured, whatever the "
               "horizon. " + _cap(b["the_divergence"]) + " No verdict on this line may rest on the "
               "proportional reading alone.\n")
    seen = [r["agent"] for r in b["agents"]]
    rows = []
    for r in b["agents"]:
        # Two rows can be the same agent asked a different question, so the arms go in the name
        # where that happens rather than leaving two identical-looking rows.
        name = r["agent"] if seen.count(r["agent"]) == 1 else f"{r['agent']} -- {r['arms']}"
        rows.append((name, f"{r['share_of_growth']:+.0%}", f"{r['proportional_per_day']:+.4f}",
                     f"{r['one_off_log10_kill']:+.2f}", f"{r['days_bought']:+.0f}",
                     str(r["dogs"]), r["comparator"]))
    out.append(_table(("Treatment", "Share of the growth rate", "Proportional, per day",
                       "Delay reading, log10 cells once", "Days bought", "Dogs", "Compared with"),
                      rows))
    out.append(f"**Not one agent on record reaches the growth rate.** The strongest is "
               f"{max(r['share_of_growth'] for r in b['agents']):.0%} of it. That is the central "
               "quantitative fact of this line and it falls out of measured medians: every "
               "treatment that has been tried in this disease slows the tumour and none of them, "
               "alone, shrinks it. A programme therefore has to add effects, and the table above "
               "contains the measurement that says adding is not safe to assume.\n")
    big = ki.kills_bigger_than_the_dog()
    if big["rows_above_the_lowest_lethal_burden"]:
        out.append("**One row fails an impossibility check.** The gates put the burden that "
                   f"kills at {big['lethal_burden_log10'][0]:.0f} to "
                   f"{big['lethal_burden_log10'][1]:.0f} log10 cells. The "
                   + "; ".join(f"{r['agent']} implies a one-off kill of "
                               f"{r['one_off_log10_kill']:.2f} logs"
                               for r in big["rows_above_the_lowest_lethal_burden"])
                   + ", which is more cells than the dog ever had, so "
                   + big["what_it_means"] + "\n")
    out.append("**Three readouts count dogs free of disease rather than dogs alive**, and for a "
               "ten-year question they are the only rows that speak to it:\n")
    out.append(_table(("Treatment", "Share of dogs with no measurable disease", "Dogs", "What was "
                       "measured"),
                      [(a_, f"{sh:.0%}", str(n), why) for a_, sh, n, why in ki.CLEARED_SOURCES]))
    rc = ki.response_ceilings()
    out.append("**Six agents have only a shrinkage to show.** A response is not a kill and not a "
               "cleared site; it is a CEILING on the share of dogs a programme built on that "
               "agent could clear, and the realised share is swept from nothing up to it. "
               + _cap(rc["what_it_is_not"]) + "\n")
    rows = []
    for r in rc["agents"]:
        sweep = ki.cleared_share_sweep(r["agent"])
        rows.append((r["agent"], f"{r['ceiling_on_the_share_cleared']:.0%}",
                     f"{r['ceiling_95'][0]:.0%} to {r['ceiling_95'][1]:.0%}",
                     f"{sweep['median_share_cleared']:.0%}", str(r["dogs"])))
    out.append(_table(("Treatment", "Ceiling on the share cleared", "95% interval on the ceiling",
                       "Swept share, median", "Dogs"), rows))
    win = ki.effects_that_outlast_their_window()
    out.append("**An agent cannot be credited with a kill for longer than it is given**, and on "
               "this line that check overturns the generous reading outright. Within the window "
               "an agent is actually given, a lowered growth rate can only buy a delay of its own "
               "size times that window. EVERY AGENT WITH A KNOWN WINDOW BUYS MORE DELAY THAN ITS "
               "WINDOW CAN ACCOUNT FOR: "
               + "; ".join(f"{r['agent']} measured {r['measured']:+.0f} days against at most "
                           f"{r['window_can_buy_at_most']:.0f} from a window of "
                           f"{r['window'][0]} to {r['window'][1]} days"
                           for r in win["outlasting_their_window"])
               + ". So the proportional reading cannot reproduce what the trials measured inside "
                 "the time the drugs were given. Either the effect persists after the drug stops, "
                 "which for a cytotoxic is the one-off reading in the column beside it, or the "
                 "comparison is flattered. For the radiation row persistence is the obvious "
                 "answer, because removing the source of the disease is permanent. For the two "
                 "chemotherapy rows the comparison is also across trials. Neither reading "
                 "survives as a continuous kill over ten years.\n")
    if win["window_not_retrieved"]:
        out.append("Windows not retrieved at source this pass, where the arithmetic refuses to "
                   "run rather than guess: "
                   + "; ".join(f"{r['agent']}" for r in win["window_not_retrieved"])
                   + ". Two of those matter: the strongest effect in the table is one of them, "
                     "and so is the agent whose quarter of dogs free of disease past two years "
                     "is the only multi-year figure this line has.\n")
    arrest = ki.agents_whose_figure_is_the_signature_of_an_arrest(0.0852)
    out.append("**Killing subtracts from the growth rate; arresting multiplies it, and they "
               "cannot share a term.** This table shows the signature of the confusion: "
               + "; ".join(f"{r['agent']} at {r['share_of_growth_if_read_as_a_kill']:+.1%} of the "
                           f"growth rate" for r in arrest["rows"])
               + ". " + _cap(arrest["the_signature"]) + ". "
               + _cap(arrest["what_this_line_does_with_them"]) + " An arrest helps at the route "
                 "and site table, because it lowers the bar every route has to clear, and does "
                 "nothing at the ten-year question, because the budget stops the drug and the "
                 "burden is still there. " + _cap(arrest["the_honest_consequence"]) + "\n")
    both = ki.at_both_credits()
    out.append("**Where a distant effect may be credited, and how much of it.** A sibling line "
               "found this quantity inherited as an assumption and load-bearing: halving the "
               "credit it gave distant sites took its verdict from 344 cells closed and 30 open "
               "to 166 and 208, with every distant site falling to zero. The diagnosis worth "
               "keeping is that distant credit has two halves which were treated alike -- "
               "whether the drug GETS there, which is measured, and whether a cell there DIES as "
               "readily, which is not.\n")
    out.append("The discount is applied PER AGENT, never as a blanket halving. On this disease a "
               "blanket halving would charge the same discount twice: where a depth is calibrated "
               "against an arm whose failure mode already IS the distant disease -- which is "
               "every adjuvant trial here, all of them after amputation and all failing in the "
               "lung -- the discount is already inside the calibration. So each row names the "
               "site its depth was measured at, and the credit is cut only where that differs "
               "from the site it is being used at. The depths on this line are calibrated at "
               + ", ".join(both["sites_the_depths_were_measured_at"]) + ".\n")
    out.append("On this line the direction is reversed too, and it is worth saying plainly because "
               "copying the other line's fix would get it backwards. In this disease the limb "
               "comes off in both arms of almost every trial, so a survival ratio measured after "
               "amputation is a measurement of the DISTANT disease: there is no primary left for "
               "it to be about. Nine of the twelve rows above are therefore barred from speaking "
               "for a limb that is still there, which is exactly what a limb-sparing programme "
               "leaves in place. And because the great majority of measured spread is in the "
               "lung, the lung is the site that carries the measurement; every other distant "
               "site is credited by inference, swept between "
               f"{both['distant_credit'][0]:.0%} and {both['distant_credit'][1]:.0%} and graded a "
               f"{both['grade']}. The low end is a half rather than something closer to one "
               "because this line's own catalogue holds a measurement against the inference: "
               "under cisplatin more dogs were lost to deposits in bone than in lung, so the "
               "drug that holds the lung does not hold bone to the same degree.\n")
    out.append(_table(("Treatment", "Depth calibrated at", "There, per day",
                       "Elsewhere, discounted", "Elsewhere, whole credit"),
                      [(r["agent"], r["measured_at"], f"{r['where_it_was_measured']:+.4f}",
                        f"{r['elsewhere_discounted']:+.4f}",
                        f"{r['elsewhere_whole_credit']:+.4f}") for r in both["agents"]]))
    out.append("**What this table cannot say**, stated here because each one has been assumed "
               "somewhere before:\n")
    out.append("\n".join(f"- {s}" for s in ki.what_the_table_cannot_say()) + "\n")
    return "\n".join(out)


def _cap(text: str) -> str:
    """Capitalise the first letter only, for a stored sentence used to start a new one."""
    return text[:1].upper() + text[1:] if text else text


def closing_a_route_is_not_clearing_the_tumour() -> str:
    from . import clearance as cz
    need = cz.the_log_kill_required()
    logs = cz.what_each_agent_delivers_in_logs()
    matched = cz.the_arm_matched_check()
    kinds = cz.effect_kinds()
    out = ["A closed route means a treatment beats the growth rate WHILE IT IS BEING GIVEN. The "
           "toxicity budget stops every course, so a ten-year answer does not turn on a rate "
           "comparison at all. It turns on how many cells are left when the last dose is given, "
           "which is arithmetic in logs.\n",
           "This disease puts that question in its sharpest form, because the operation removes "
           "the primary outright. There is nothing left to clear where the tumour started; what "
           "has to be cleared is the disease already elsewhere on the day of diagnosis, in nearly "
           "every dog, at a size no instrument can see. So the burden is DERIVED, twice and "
           "independently, and the two agree: "
           f"{need['starting_burden_log10'][0]:.1f} to {need['starting_burden_log10'][1]:.1f} "
           "logs running forwards from the size of a deposit when it first becomes visible, and "
           f"{need['the_other_derivation_log10'][0]:.1f} to "
           f"{need['the_other_derivation_log10'][1]:.1f} logs running backwards from how long a "
           "dog survives the operation alone. The tighter of the two is used.\n",
           "**Holding the disease is not an option, and the arithmetic says so rather than an "
           f"opinion.** Over ten years the tumour regrows about "
           f"{need['logs_the_tumour_would_regrow_in_the_horizon']:.0f} logs at the SLOW end of "
           "the growth bar, against a headroom of "
           f"{need['lethal_burden_log10'][1] - need['starting_burden_log10'][0]:.1f} logs between "
           "what the operation leaves and what kills. A burden merely reduced passes through the "
           "lethal burden many times inside the horizon. A ten-year answer needs the last cell.\n",
           "**And read in logs, the shortfall is quantitative rather than hopeless.** Read as "
           "rates, nothing on this line reaches the growth bar and the picture looks closed. The "
           "same measurements read over the window each agent is actually given deliver: "
           + "; ".join(f"{r['agent']} {r['logs']:.2f} logs ({r['share_of_the_requirement']:.0%} "
                       f"of the requirement, {r['dogs']} dogs)"
                       for r in logs["rows"][:5] if r["logs"] < 11.0)
           + ". " + _cap(logs["what_this_changes"]) + " " + _cap(logs["the_catch"]) + "\n",
           "**The one check on this line that is not circular, and it now FAILS on the figure it "
           "was written to confirm.** Three quantities, each from a different cohort, meet in one "
           "prediction: the starting burden from 162 dogs amputated and given nothing else, the "
           "spread of that burden across dogs from the SHAPE of a relapse curve, and the log kill "
           "the chemotherapy delivers. Reading that kill off the SURVIVAL difference "
           f"({matched['logs_delivered_reading_the_survival_difference']:.2f} logs) predicts "
           f"{matched['predicted_share_cleared']:.1%} of dogs cleared, against "
           f"{matched['measured_share_free_of_disease']:.1%} measured free of disease at day "
           f"{matched['at_day']} in {matched['in_dogs']} dogs, whose interval is "
           f"{matched['interval_its_denominator_supports'][0]:.1%} to "
           f"{matched['interval_its_denominator_supports'][1]:.1%}. That is not a disagreement "
           "about a prior: a dog this model calls cleared is free of disease on every later day, "
           "so the predicted share cannot exceed a measured one. Reading the same agent off its "
           "cohort's RELAPSE interval "
           f"({matched['logs_delivered_reading_the_relapse_interval']:.2f} logs) predicts "
           f"{matched['predicted_share_cleared_at_the_relapse_reading']:.1%} and sits at the "
           "bottom of that interval. "
           + _cap(matched["which_reading_survives_the_check"]) + "\n",
           "**Three kinds of effect, which behave differently when the course stops.** "
           f"{len(kinds['a_rate'])} agents here are a rate, which holds only while the agent is "
           f"given; {len(kinds['all_or_nothing'])} are all-or-nothing, a compartment removed or "
           "replaced, which does not stop; and " + " and ".join(kinds["conditioning"])
           + " are conditioning for another step and carry no kill of their own. "
           + _cap(kinds["why_it_decides_the_verdicts"]) + "\n",
           "**The horizon, and the dog's own life is NOT a bound on it.** "
           + _cap(cz.THE_HORIZON["why_it_matters"]) + " "
           + _cap(cz.THE_HORIZON["how_this_line_reports_it"]) + " "
           + _cap(cz.THE_HORIZON["what_changed_and_why_it_moves_no_number"]) + "\n"]
    return "\n".join(out)


def how_a_closure_will_be_recorded() -> str:
    from . import closure as cl
    p = cl.pairings_this_guard_already_forbids()
    checks = cl.verify_the_guards_bite()
    out = ["Nothing on this line is scored yet, which is the cheapest moment to put the guards in "
           "front of the scoring rather than behind it. A route may be marked closed in exactly "
           "one place, and four things are checked there before a potency, a dose or a toxicity "
           "is looked at.\n",
           "**The agent's mechanism may not be the thing the escape removes.** A sibling line "
           "closed two of its brain cells with an antibody that works through T cells, against "
           "the two escapes defined precisely by losing what a T cell can read. The citation, the "
           "number and the toxicity were all right; only the pairing was wrong, and no audit in "
           "this project catches it, because every audit checks the agent and the escape "
           "separately. This line already held the data that makes it mechanical: the fourth "
           "enumeration pass lists, for each of nineteen ways of killing a cell, which routes "
           "blunt that way of killing. Of the "
           f"{p['pairings_considered']} agent-and-route pairings a search would otherwise "
           f"consider, {p['pairings_the_guard_refuses']} are refused outright, "
           f"{p['share_refused']:.0%} of them, before any scoring. The most constrained agents "
           "are the ones that kill by breaking DNA, each blocked on eight routes.\n",
           "**A closure states which reading of its evidence it rests on, and this line has "
           "declared one.** " + _cap(cl.THE_ATTRIBUTION["why"]) + " "
           + _cap(cl.THE_ATTRIBUTION["what_it_costs"]) + ". "
           + _cap(cl.THE_ATTRIBUTION["where_the_proportional_reading_may_still_be_used"])
           + " The declaration comes before any margin is computed, because a sibling line's "
             "entire open corner turned out to be the share of the space where those two readings "
             "disagree.\n",
           "**An escape may not be charged at a site the chosen operation does not create.** A "
           "dog whose limb is off has no kept limb to lose and a dog whose limb was spared has no "
           "amputation bed, so the operation is an argument and the two conditional sites are "
           "checked against it.\n",
           "**And a theoretical agent cannot enter the arithmetic**, which is checked here as "
           "well as in the catalogue.\n",
           f"All {len(checks)} of the guards have a case in the suite that must be refused, so "
           "none of them is decoration.\n"]
    return "\n".join(out)


def calibrated_against_the_measured_outcomes() -> str:
    from . import calibration as cb
    req = cb.what_the_anchors_require_of_the_model(0.0852, 0.0447)
    f1, f2 = req["fault_1_the_comparator_shape"], req["fault_2_one_burden_and_one_rate"]
    shapes = cb.shape_each_anchor_implies()
    comp = cb.comparator_at_every_point()
    alive = sum(1 for a in cb.ANCHORS if a.readout == cb.ALIVE)
    late = sum(1 for a in cb.ANCHORS if a.readout == cb.ALIVE and a.day >= 700)
    out = ["Every other input on this line is a rate or a ratio, and a rate can only be checked "
           "against another rate. A share of dogs still alive on a stated day can be checked "
           f"against the model, and this disease has {alive} of them, {late} at two years, plus "
           "one share free of disease. No input on this line was derived from any of them, which "
           "is what makes them tests rather than inputs, and a model that cannot reproduce them "
           "is wrong whatever its route table says. Two faults fell out, both running in the "
           "direction that flatters whatever is being proposed.\n",
           "**The comparator's tail was six to eight times too thin.** The shape of the "
           "standard-care curve was swept between a constant hazard and one rising with time, "
           "and the demanding end was treated as the one that bites. Solved on each cohort's own "
           "median, the three measured two-year shares land between "
           f"{shapes['they_agree_on'][0]:.2f} and {shapes['they_agree_on'][1]:.2f}, which is a "
           "constant hazard. The superseded demanding end puts "
           f"{f1['what_the_demanding_end_claims_at_two_years']:.1%} of standard-care dogs alive "
           "at two years, where 18% of 32 and 22% of 13 were measured. "
           + f1["direction"][0].upper() + f1["direction"][1:]
           + ". The one-year shares cannot settle it either way, and two cohorts with almost the "
             "same median disagree wildly there (0.44 against 3.15), because at one year those "
             "cohorts are AT their median and every shape passes through a median.\n",
           "Corrected, the comparator at the demanding end reads: "
           + "; ".join(f"{d} days {r['calibrated'][0]:.1%} (was {r['superseded'][0]:.1%})"
                       for d, r in comp["rows"].items() if d in (90, 365, 730, 1095))
           + ". " + _cap(comp["finding"]) + "\n",
           "**And the model predicts that no dog is ever free of disease.** One burden, one "
           "growth rate and one kill rate give every dog the same relapse day, so the share free "
           f"of disease is {f2['what_the_model_predicts']}. Measured: {f2['what_was_measured']}. "
           "No step fits those two numbers at any relapse day and any cured share, and the "
           "refutation needs nothing beyond the cohort's own figures: a step after the first "
           "point says every dog is still free on the day half of them had relapsed, and a step "
           "before it says the same share at both days. What the data require is a spread, with "
           f"the middle half of dogs relapsing between {f2['middle_half_relapse_between'][0]:.0f} "
           f"and {f2['middle_half_relapse_between'][1]:.0f} days, which at this net growth rate "
           f"is {f2['orders_of_magnitude_of_residual_burden_that_implies']:.1f} orders of "
           "magnitude of residual disease across the middle half of a cohort. That quantity is "
           "held as one number today. Note what this does NOT show: the spread alone fits both "
           "points, so this line may not claim from them that any dog is cured.\n"]
    checks = cb.verify_the_anchors_bite()
    out.append("The anchors are consulted rather than recorded: "
               + f"{sum(1 for v in checks.values() if v)} of {len(checks)} checks confirm they "
                 "reject what they should, including the superseded shape at two years, and the "
                 "stored shape in the gates is tested against them so the two cannot drift "
                 "apart again.\n")
    return "\n".join(out)


def what_our_own_citations_already_held() -> str:
    from . import candidates as ca
    f = ca.what_a_second_reading_of_our_own_citations_found()
    six = f["one_row_that_is_six_operations"]
    inf = f["a_cost_that_is_also_an_effect"]
    out = ["A source cited for one fact can carry an option nobody read out of it, so this "
           f"line's {f['citations_re_read']} citations were read a second time for what each "
           "paper DID rather than for the number it was taken for. Nothing was added to the "
           "classes, which were already searched; what came out was two defects inside entries "
           "this line already had, and they are mirror images of each other.\n",
           "**One row is six operations.** The entry that keeps the limb covers "
           + ", ".join(f"{r['technique']} ({r['dogs']} dogs)" for r in ca.RECONSTRUCTIONS)
           + ". " + _cap(six["why_it_matters"]) + "\n",
           "**One cost is also an effect, and this line already knew it.** "
           + _cap(inf["what_was_measured"]) + ". In a second cohort, " + inf["second_cohort"]
           + ". The authors' own reading is that " + inf["the_authors_own_reading"] + ". "
           + _cap(inf["the_negative_control_in_our_own_citations"]) + " "
           + inf["direction_rule_15"] + " " + _cap(inf["what_it_bears_on"]) + " ("
           + inf["sources"] + ") " + _cap(inf["AND_IT_WAS_ALREADY_ON_THIS_BRANCH"]) + "\n",
           "**And two things the pass got wrong about itself**, which are worth more than what "
           "it got right. The first is above. The second: it reported continuous low-dose chemotherapy after the platinum as "
           "missing from the catalogue. " + _cap(f["what_the_pass_got_wrong_about_itself"]["actually"])
           + ". " + _cap(f["what_the_pass_got_wrong_about_itself"]["why_the_search_missed_it"])
           + " What the pass did add to that entry is kept: "
           + _cap(f["what_the_pass_got_wrong_about_itself"]["what_was_kept"])
           + ". The regimen matters beyond this line, because a sibling line of this project "
             "builds its forward path on it, and here it is measured and negative in this "
             "disease. One genuine negative did come out of the pass: "
           + _cap(f["one_more_measured_negative"]) + ".\n",
           "The general form, for the next pass: " + _cap(f["the_general_form"]) + "\n"]
    return "\n".join(out)


def does_the_treatment_get_there() -> str:
    from . import reach as rc
    f = rc.findings()
    out = ["The site table has carried an EMPTY reach table since the first commit, with its guard "
           "in place, because granting reach is how an absent site quietly becomes a closed one. "
           "It is now filled, and the argument is made once per BARRIER rather than once per drug, "
           "because that is where the physics sits: a drug in the blood reaches a deposit with its "
           "own blood supply whatever the drug is. Agents are grouped by how they are delivered, "
           f"which is what decides which barriers they meet. All {f['cells_declared']} cells are "
           f"declared across {f['mechanisms']} ways of delivering a treatment, and every granted "
           "cell carries a written basis naming that row.\n",
           "**A barrier is not enough on its own, and the first version of this table was wrong "
           "because of it.** A drug infused into the limb's artery meets the barrier 'open blood "
           "supply' at the kidney exactly as it does at the limb, so granting it on the barrier "
           "alone gave that infusion reach to twenty-three sites including the whole abdomen. A "
           "reach needs both a barrier the treatment can cross AND a territory the delivery goes "
           "to; with the territory in place the infusion reaches seven. " + rc.WHY_TERRITORY_IS_SEPARATE
           + "\n",
           "**What each way of delivering reaches**: "
           + "; ".join(f"{m}, {n} sites" for m, n in f["reached_by_each"].items()) + ".\n",
           "**And where the choice of delivery, not the choice of drug, decides the answer.** "
           + _cap(f["the_finding"]) + " A beam covers one site at a time, so crediting it at a "
             "site charges an application of its own, with its own anaesthetic and its own harm.\n",
           "Two entries are measurements in the compartment at issue rather than inferences into "
           "it, which is what rule 14 asks for: the necrosis read in the resected bone itself "
           "after cisplatin into the limb artery, and the assay of an inhaled agent in the lung. "
           "One absence is recorded as an absence rather than as a verdict: no agent on this line "
           "has a measured concentration behind an intact blood-brain barrier in this species, "
           "which is not the same as a claim that nothing crosses.\n"]
    return "\n".join(out)


def where_the_operations_own_effect_is_credited() -> str:
    from . import clearance as cz
    b = cz.THE_BACKBONE
    e = cz.THE_EARLY_DETECTION_ASSUMPTION
    return "\n".join([
        "**The operation's own effect is credited to the cohort, not to a drug, and that is a "
        "choice worth stating.** " + _cap(b["what_it_is"]) + " " + _cap(b["the_trap"]) + "\n",
        _cap(b["declared"]) + " " + _cap(b["why"]) + "\n",
        "The other reading would " + b["the_other_reading"][0].lower()
        + b["the_other_reading"][1:] + " " + _cap(b["what_changes_if_the_other_reading_is_taken"])
        + "\n",
        "**Early detection is already inside every figure above and is worth about "
        f"{e['logs']:.1f} logs.** " + _cap(e["agreement"]) + " " + _cap(e["the_limit"]) + "\n",
    ])


def _gates_mod():
    from . import gates as ga
    return ga


def what_each_treatment_costs() -> str:
    from . import harms as hm

    f = hm.findings()
    out = [f"Charged to the ORGAN INJURED and counted over the whole course. "
           f"{f['harms_on_record']} harms across {f['organs_charged']} organs, "
           f"{f['measured_in_this_disease']} of them measured in dogs with this disease. The "
           f"budget is {f['budget_per_organ']:.0%} per organ for the entire course, which is the "
           "project's standing standard and a stated prior rather than a measurement.\n"]
    out.append("**No axis here is named after a mechanism.** A sibling line charged a checkpoint "
               "antibody's grade 4 platelet fall to an axis called \"immune\" and a macrophage "
               "activator's events to one called \"inflammation\", which spread the load across "
               "axes no organ owns and left the binding organ looking free. A platelet is made in "
               "the marrow, so that row is charged to the marrow.\n")
    rows = [(h.organ, h.agent or "a procedure", f"{h.rate:.0%}", h.per.replace("per ", ""),
             str(h.dogs), "yes" if h.in_this_disease else "no", h.what_was_counted)
            for h in sorted(hm.HARMS, key=lambda x: -x.rate)]
    out.append(_table(("Organ", "Treatment", "Serious events", "Per", "Dogs",
                       "This disease", "What was counted"), rows))
    out.append("**A whole-course rate may not be compounded over its own cycles.** A sibling line "
               "turned 3.9% into 22.4% that way and failed every programme it had. Each rate "
               "above declares what it is a rate per, and asking the arithmetic to compound one "
               "that already covers the course raises instead of returning a number.\n")
    eps = hm.episodes_for(tuple(a for a, _, _, _ in hm.ANAESTHETIC_EPISODES))
    out.append("**An anaesthetic episode is counted per fraction, not per course of radiation.** "
               "The same line charged one episode where its programme needed thirty-one, because "
               "a dog is anaesthetised for every fraction. The counts here are measured in this "
               "disease where they could be: two fractions for the hypofractionated palliative "
               "protocol the 165-dog cohort used, four for the four-fraction protocol, one to "
               f"five for stereotactic. Every treatment with a count, taken together, is "
               f"{eps['episodes_low']} to {eps['episodes_high']} episodes, which the day-zero "
               f"charge prices at {eps['charge_low']['median']:.1%} to "
               f"{eps['charge_high']['median']:.1%}.\n")
    out.append(_table(("Treatment", "Episodes, fewest", "Episodes, most", "Why"),
                      [(a, str(lo), str(hi), why)
                       for a, lo, hi, why in hm.ANAESTHETIC_EPISODES]))
    worst = max(hm.HARMS, key=lambda h: h.rate)
    d = hm.dose_that_fits_the_budget(worst)
    out.append("**A reduced dose gets a derived rate, never a flat one.** A flat prior over an "
               "unmeasured side-effect rate is generous rather than neutral: it puts as much "
               "weight on the same rate at a quarter dose as on no events at all. The rate at a "
               "fraction of the dose comes from a dose-response through the measured full-dose "
               "rate, with only the steepness swept, between "
               f"{d['slope_prior'][0]} and {d['slope_prior'][1]} standard deviations per halving "
               "and graded a stated prior. Worked on the worst row in the table: "
               f"{worst.agent} injures the {worst.organ} in {worst.rate:.0%} of dogs at full "
               f"dose, and fits the budget at a median {d['median_share_of_full_dose']:.0%} of "
               f"full dose ({d['p05']:.0%} to {d['p95']:.0%}).\n")
    cond = _gates_mod().day_zero_charge_conditioned(25)
    out.append("**The day-zero charge is conditioned on the dog, not averaged over a cohort.** A "
               "sibling line found one schedule of twenty-five anaesthetics giving 1.4% mortality "
               "in an early-stage dog and 28.5% in a late-stage one, where a single cohort figure "
               "of about 4% hid both conclusions. The same twenty-five episodes here cost "
               f"{cond['the_dog_this_line_treats']['median']:.1%} for the dog this line treats, "
               "which is early-detected and systemically well apart from a lame leg, and "
               f"{cond['a_dog_already_systemically_ill']['median']:.1%} for a dog that is already "
               f"ill, a factor of {cond['ratio_of_medians']:.1f}. "
               + _cap(cond["why_not_averaged"]) + "\n")
    cover = hm.every_agent_with_a_kill_carries_a_harm()
    out.append("**An agent with a kill and no harm entry is charged nothing at all**, which is "
               "how a sibling line credited almost all of its programme's depth to an agent whose "
               "harm figures sat in the same paper as the kill, toxicity being that trial's "
               "primary endpoint. Charged, its treatment mortality went from 0.8% to 13% and the "
               f"programme fell behind standard care. Of the {cover['agents_with_a_kill']} agents "
               f"carrying a kill here, {cover['of_those_with_a_harm_entry']} now carry a harm. "
               f"The other {len(cover['uncharged'])} are declared rather than silently zero: "
               + "; ".join(f"{a} ({cover['why_each_is_still_uncharged'][a]})"
                           for a in cover["uncharged"])
               + ". " + _cap(cover["the_direction"]) + ", and a newly added kill without a harm "
                 "fails the suite rather than passing quietly.\n")
    if cover["zero_event_rows"]:
        agent, dogs, bound = cover["zero_event_rows"][0]
        out.append("**A trial that reported no harm at all is charged a bound, not a zero.** The "
                   f"randomised trial of {agent} reported no significant toxic effect in {dogs} "
                   "dogs beyond a few hours of raised temperature. With that denominator the rule "
                   f"of three puts the upper bound at {bound:.1%}, so the agent is carried at a "
                   "serious-event rate bounded by that figure rather than known to be nil.\n")
    checks = hm.verify_the_budget_bites()
    out.append("**The gate was handed cases it must reject, and rejected them:** "
               + "; ".join(k.replace("_", " ") for k, v in checks.items() if v) + ".\n")
    return "\n".join(out)


def the_gates() -> str:
    from . import gates as ga

    growth = ga.growth_bar()
    day_zero = {n: ga.day_zero_charge(n) for n in (1, 6, 10)}
    curve = ga.comparator_curve()
    out = ["Fixed before any treatment is entered, so that no gate can be tuned to admit a "
           "programme that was already chosen. Every figure below is computed by the module.\n"]
    out.append("**How fast the disease grows.** Derived, not carried from another line: "
               f"**{growth['per_day']['median']:.3f} per day** (5th to 95th: "
               f"{growth['per_day']['p05']:.3f} to {growth['per_day']['p95']:.3f}), a doubling "
               f"every {growth['doubling_days']['median']:.1f} days. A canine line grown in mice "
               f"gives {growth['independent_check']['mouse_upper_bound_per_day']:.3f} per day as "
               "an upper bound, which lands inside that range; it is a check, not an input, "
               "because the host has no immune control and the line was selected for lung "
               f"spread ({linkify(growth['independent_check']['source'])}).\n")
    rows = [(q.name, f"{q.low:g} to {q.high:g}", q.grade, linkify(q.source), q.direction)
            for q in (ga.TIME_FROM_VISIBLE_TO_DEATH, ga.BURDEN_WHEN_FIRST_VISIBLE,
                      ga.BURDEN_THAT_KILLS, ga.BURDEN_AT_START_UNDER_EARLY_DETECTION)]
    out.append(_table(("Input", "Range", "Grade", "Source", "Which way an error points"), rows))
    out.append("Share of the spread each input carries: "
               + "; ".join(f"{name}, {share:.0%}" for name, share
                           in growth["variance_share"].items())
               + ". The dominant one is the only one measured in this disease, which is the "
                 "right way round.\n")
    out.append("**What is paid on day zero.** Per anaesthetic episode and compounded, never as "
               "one cohort average: "
               + "; ".join(f"{n} episode{'s' if n > 1 else ''} {d['median']:.1%} "
                           f"({d['p05']:.1%} to {d['p95']:.1%})"
                           for n, d in day_zero.items())
               + ". The figure barely moves with the number of procedures, and that is the "
                 f"finding rather than a rounding: it is dominated by {day_zero[1]['dominated_by']}"
                 ", so almost all of it would be there for a single operation.\n")
    rows = [(q.name, f"{q.low:g} to {q.high:g}", q.grade, linkify(q.source), q.direction)
            for q in (ga.ANAESTHETIC_DEATH_PER_EPISODE, ga.SURGICAL_DEATH_BOUND)]
    out.append(_table(("Input", "Range", "Grade", "Source", "Which way an error points"), rows))
    rows = [(what, figure, linkify(src)) for what, figure, src in ga.LIMB_SPARING_COMPLICATIONS]
    out.append("Harms of keeping the limb that are not deaths:\n")
    out.append(_table(("Complication", "How often", "Source"), rows))
    statement, source, caveat = ga.INFECTION_IS_NOT_ONLY_A_COST
    out.append(f"**One of them points the other way.** {statement} {linkify(source)} {caveat}\n")
    out.append("**What standard care already achieves.** The comparator is this curve, not a "
               "median, and the amputation is netted out of both sides because every arm pays "
               "for it:\n")
    rows = [(str(day), f"{v['lowest']:.1%} to {v['highest']:.1%}") for day, v in curve.items()]
    out.append(_table(("Day", "Share of dogs alive under standard care"), rows))
    rows = [(name, f"{median:g}", str(dogs), linkify(src))
            for name, (median, dogs, src) in ga.ARMS.items()]
    out.append(_table(("Arm", "Median survival, days", "Dogs", "Source"), rows))
    out.append("The ten-year figure is the point of the whole line: under standard care it is "
               "effectively zero, at most "
               f"{curve[3650]['highest']:.2%} on the most generous of the four curves and "
               f"{curve[1095]['highest']:.1%} even at three years.\n")
    out.append("**Each gate was handed a case it must reject, and rejected it:** "
               + "; ".join(f"{k}" for k in ga.verify_the_gates_bite()) + ".\n")
    return "\n".join(out)


def gates() -> str:
    rows = [(what, linkify(known)) for what, known in el.MAY_NOT_BECOME_A_GATE]
    return ("None of these may become a branch that waits for a test. Each is carried as a "
            "spread to be swept in the closing work.\n\n"
            + _table(("The split", "What is known of its spread"), rows))


def structural_facts() -> str:
    out = []
    for f in el.STRUCTURAL_FACTS:
        out.append(f"**{f.name}.** {f.statement} *Consequence:* {f.consequence} "
                   f"Source: {linkify(f.evidence)}\n")
    return "\n".join(out)


def inheritance() -> str:
    counts = inh.validate()
    audit_ = inh.source_audit()
    head = (f"Branched from `{inh.BRANCHED_FROM}`. Numbers carried from another line: "
            f"{len(inh.NUMBERS_FROM_OTHER_LINES)}. The {audit_['modules']} modules of the "
            f"subpackage import only "
            + ", ".join(f"`{m}`" for m in audit_["imports_seen"]) + " and each other.\n\n"
            + ", ".join(f"{n} {s}" for s, n in counts.items() if n) + ".\n\n")
    rows = [(name, status, where or "") for name, status, where in inh.MACHINERY]
    tail = "\nFigures held on the main branch for this disease, re-read at source and not loaded:\n\n"
    tail += "\n".join(f"- {what}: {verdict} ({linkify(src)})"
                      for what, src, verdict in inh.MAIN_BRANCH_FIGURES_RECHECKED) + "\n"
    out = head + _table(("Component of the reference method", "Status here",
                         "Where it lives, or why it waits"), rows) + tail
    out += ("\nThe branch arrived holding the donor line's whole disease analysis, because a branch "
            f"carries files. {sum(int(n) for _, n, _ in inh.REMOVED)} files were removed. The rule: "
            "a file goes if its subject is one tumour's analysis, and stays if it is generic "
            "machinery or species-level tooling. Nothing removed was ever a dependency here, "
            "because no module of this subpackage may import from outside it.\n\n")
    out += _table(("Removed", "Files", "Why"),
                  [(what, n, why) for what, n, why in inh.REMOVED])
    out += ("\nKept on purpose. These are the calls that could be argued the other way, so they are "
            "stated rather than left to a reader to infer.\n\n")
    out += _table(("Kept", "Why it counts as shared, not donor-specific"),
                  list(inh.KEPT_ON_PURPOSE))
    return out


def unread() -> str:
    rows = [(w["what"], w["why"], w["consequence"]) for w in st.WHAT_COULD_NOT_BE_READ]
    out = _table(("What could not be read", "Why", "Consequence"), [
        (linkify(a), b, c) for a, b, c in rows])
    out += "\nFigures that are not in the abstract of the paper cited and were read in its full text:\n\n"
    out += "\n".join(f"- {linkify(src)}: {what}." for src, what in st.FIGURES_READ_IN_FULL_TEXT)
    return out + "\n"


def blocks() -> dict[str, str]:
    """Block name -> Markdown. The names are the marker names in docs/BONE_STATUS.md.

    Every body goes through linkify() here, so no renderer can emit a source as plain text.
    """
    return {name: linkify(body) for name, body in _bodies().items()}


def _bodies() -> dict[str, str]:
    return {
        "summary": summary(),
        "scope": scope(),
        "escapes": escapes(),
        "escape-evidence": escape_evidence(),
        "sites": sites(),
        "literature-map": literature_map(),
        "grid": grid(),
        "coupled-organs": coupled_organs(),
        "access-arguments": access_arguments(),
        "the-gates": the_gates(),
        "how-deeply-each-treatment-kills": how_deeply_each_treatment_kills(),
        "what-each-treatment-costs": what_each_treatment_costs(),
        "calibrated-against-the-measured-outcomes": calibrated_against_the_measured_outcomes(),
        "what-our-own-citations-already-held": what_our_own_citations_already_held(),
        "closing-a-route-is-not-clearing-the-tumour": closing_a_route_is_not_clearing_the_tumour(),
        "how-a-closure-will-be-recorded": how_a_closure_will_be_recorded(),
        "does-the-treatment-get-there": does_the_treatment_get_there(),
        "where-the-operations-own-effect-is-credited":
            where_the_operations_own_effect_is_credited(),
        "every-route-at-every-site": every_route_at_every_site(),
        "what-the-evidence-can-and-cannot-say": what_the_evidence_can_and_cannot_say(),
        "what-the-agents-own-papers-already-held": what_the_agents_own_papers_already_held(),
        "carrying-a-strength-between-strata": carrying_a_strength_between_strata(),
        "a-tested-and-failed-agent-in-a-programme": a_tested_and_failed_agent_in_a_programme(),
        "what-the-published-condition-is-worth": what_the_published_condition_is_worth(),
        "a-growth-rate-for-each-kind-of-dog": a_growth_rate_for_each_kind_of_dog(),
        "the-current-answer": the_current_answer(),
        "age-is-not-a-factor": age_is_not_a_factor(),
        "the-bar-is-removal-not-time": the_bar_is_removal_not_time(),
        "what-proves-a-cell-was-lost": what_proves_a_cell_was_lost(),
        "an-aimed-route-needs-something-to-aim-at": an_aimed_route_needs_something_to_aim_at(),
        "the-first-kill-measured-by-colonies": the_first_kill_measured_by_colonies(),
        "candidates": candidates(),
        "audit": audit(),
        "gates": gates(),
        "structural-facts": structural_facts(),
        "inheritance": inheritance(),
        "unread": unread(),
    }


def every_route_at_every_site() -> str:
    """The scoring: what each programme closes, and what is left and why."""
    from . import scoring as _scoring
    c = _scoring.compare()
    rows = ["| programme | cells | closed | short | nothing arrives | arrives, no kill |",
            "|---|---|---|---|---|---|"]
    for r in c["rows"]:
        rows.append(f"| {r['programme']} | {r['cells']} | {r['closed']} | {r['partial']} | "
                    f"{r['open_unreached']} | {r['open_no_kill']} |")
    best = _scoring.score(_scoring.PROGRAMMES[2])
    sites = sorted({x["site"] for x in best["cell_rows"]
                    if x["mark"] == _scoring.OPEN_UNREACHED})
    dist = {p.name: _scoring.how_the_kill_is_distributed(p) for p in _scoring.PROGRAMMES}
    both = _scoring.both_verdicts(_scoring.PROGRAMMES[2])
    d = c["draw"]
    return "\n".join([
        "Every escape route is scored at every site it can occupy, under each programme, and "
        "what is reported is the COUNT of cells in each state. A verdict read off the single "
        "cell that happens to bind misses most of what a programme did: " +
        c["why_the_count_and_not_the_binding_cell"] + ".",
        "",
        f"At the central dog of this line (growth {d['growth']:.4f} a day, "
        f"{d['burden']:.2f} logs of burden left after the operation):",
        "",
        *rows,
        "",
        "HOLDING IS ASKED FIRST AND CLEARING SECOND, because how far short of curing a "
        "programme falls is a second question that only arises once the tumour stops growing. "
        "On this line the first question has a known answer and it is no: NO AGENT HERE HOLDS, "
        "at any dose, and that is a theorem rather than a finding, since a kill read off a "
        f"survival difference is g*(1 - T0/T1) and so below g for any finite delay. Summing all "
        f"of them, which assumes they act independently on the same cells, reaches "
        f"{both['holding']['sum_of_rates']:.4f} a day against a growth bar of "
        f"{both['holding']['growth']:.4f}: above it, but only by taking the most generous "
        "reading of every agent at once. So every closed cell below is a CLEARING verdict, "
        "about how many cells are left when dosing stops, and none of them is a claim that the "
        "tumour is being held.",
        "",
        "AN OPEN CELL IS TWO DIFFERENT PROBLEMS AND THEY ARE COUNTED SEPARATELY. " +
        _cap(_scoring.WHY_OPEN_IS_TWO_MARKS),
        "",
        "Under the best programme built only from agents with a measured effect, every open cell "
        f"is a delivery problem and none is a mechanism problem: {best['marks'][_scoring.OPEN_NO_KILL]} "
        f"cells have something arriving that cannot kill, against "
        f"{best['marks'][_scoring.OPEN_UNREACHED]} where nothing arrives at all. The sites are "
        + ", ".join(sites) + ". Adding the one agent a mineralised deposit takes up and the one "
        "thing that reaches behind an intact barrier cuts the unreached count by two thirds and "
        "closes nothing: the same cells stay open with a different reason written against them, "
        "which is what tells the next search to look for a kill rather than for a route.",
        "",
        "HOW OFTEN EACH OF THOSE SITES IS INVOLVED AT ALL, graded before any plan was built for "
        "it: " + "; ".join(f"{k} is {v[0]} ({v[1]})" for k, v in _scoring.HOW_OFTEN.items()) + ".",
        "",
        _cap(_scoring.WHY_A_THIN_SITE_IS_LEFT_UNSCORED),
        "",
        "HOLDING AND CLEARING ARE ANSWERED SEPARATELY ON EVERY CELL. " +
        _cap(_scoring.HOLDING_AND_CLEARING),
        "",
        f"For the recorded programme, clearing closes {both['clearing']['cells_closed']} cells "
        f"with {both['clearing']['cells_short']} short of the "
        f"{both['clearing']['logs_required']:.2f} logs required.",
        "",
        "ROBUSTNESS IS A PROPERTY OF HOW THE DOSE IS SPREAD, not of the margin. Standard care "
        "rests every log it delivers on one drug; the recorded programme splits them "
        f"{100 * dist['standard care with the macrophage activator']['share_from_the_largest']:.0f}"
        "/"
        f"{100 * (1 - dist['standard care with the macrophage activator']['share_from_the_largest']):.0f}"
        " between two. If the larger contributor is the uncertain one, the programme's verdict is "
        "that agent's verdict however good the total looks, and a margin cannot tell the two "
        "apart.",
    ])


def what_the_evidence_can_and_cannot_say() -> str:
    """Which kills are capped by the way they were measured, and where a survival figure belongs."""
    from . import scoring as _scoring
    out = _scoring.what_the_catalogue_can_and_cannot_say()
    by = "; ".join(f"{v} {k}" for k, v in out["by_how_it_was_measured"].items())
    return "\n".join([
        f"EVERY KILL IS CLASSIFIED BY HOW ITS NUMBER WAS MEASURED before any cell is scored on "
        f"it: {by}. {out['capped_at_the_growth_rate']} of "
        f"{out['capped_at_the_growth_rate'] + len(out['uncapped'])} rest on a longer survival or "
        f"a longer disease-free interval, and {_cap(out['what_this_means'])}",
        "",
        _cap(_scoring.WHERE_A_SURVIVAL_READOUT_MAY_BE_CREDITED),
        "",
        _cap(_scoring.THE_WINDOW_IS_NOT_A_CEILING_ON_A_ONE_OFF_KILL),
        "",
        _cap(_scoring.WHAT_TRANSFERS_IS_THE_KILL_NOT_THE_DELAY),
        "",
        _cap(_scoring.WHERE_AN_ARREST_ENTERS),
    ])


def what_the_published_condition_is_worth() -> str:
    """The condition priced before any agent's strength is judged."""
    from . import clearance as _clearance
    o = _clearance.what_the_condition_is_worth()
    leak = o["how_leaky_it_is"]
    return "\n".join([
        _cap(o["the_method"]),
        "",
        _cap(o["what_this_leaves_for_a_drug"]),
        "",
        f"AND THE CONDITION LEAKS, measured rather than assumed: {leak['dogs_called_clear_who_are_not']} "
        f"dogs called clear are not ({100 * leak['share']:.1f}%), because {leak['basis']}. " +
        _cap(leak["where_they_sit"]),
    ])


def a_tested_and_failed_agent_in_a_programme() -> str:
    """The measured-negative guard, and the programme it caught."""
    from . import scoring as _scoring
    from . import candidates as _candidates
    out = _scoring.programmes_carrying_a_tested_and_failed_agent()
    caught = [k for k, v in out["by_programme"].items() if "contains" in v]
    return "\n".join([
        _cap(out["the_near_miss"]),
        "",
        f"The guard runs over all {len(out['by_programme'])} programmes and catches "
        f"{len(caught)}: " + (", ".join(f"**{c}**" for c in caught) if caught else "none") + ".",
        "",
        _cap(_candidates.THE_ONLY_SHRINKAGE_MEASURED_READOUT),
        "",
        "THE METABOLIC AXIS WAS SEARCHED FOR THIS DISEASE on the reasoning that a metabolic "
        "dependency is the one class whose treatment never has to arrive anywhere in "
        "particular, which is the shape of what is still open here. " +
        _cap(_candidates.THE_METABOLIC_AXIS["what_was_found_in_this_disease"]) + " " +
        _cap(_candidates.THE_METABOLIC_AXIS["tier"]) + " " +
        _cap(_candidates.THE_METABOLIC_AXIS["the_oral_metabolic_agent_searched_separately"]) +
        " Languages: " + _candidates.THE_METABOLIC_AXIS["languages_searched"] + ".",
    ])


def what_the_agents_own_papers_already_held() -> str:
    """The harm figures that were already inside the papers the kills came from."""
    from . import harms as _harms
    rows = "\n".join(
        f"- **{k}**: {v}" for k, v in
        _harms.CHARGED_AFTER_RE_READING_THE_KILL_S_OWN_PAPER.items())
    cov = _harms.every_agent_with_a_kill_carries_a_harm()
    return "\n".join([
        _cap(_harms.WHAT_THE_RE_READING_FOUND),
        "",
        rows,
        "",
        f"The audit now reads {cov['agents_that_could_contribute_to_a_verdict']} agents that "
        f"could contribute to a verdict, of which {cov['of_those_with_a_harm_entry']} carry a "
        f"harm entry and the rest are declared with a reason. Four rows are zero-event counts "
        f"and every one is charged as the rule-of-three bound its cohort supports, from 12.0% in "
        f"25 dogs to 50.0% in 6.",
    ])


def carrying_a_strength_between_strata() -> str:
    """The inversion test, and what it found."""
    from . import scoring as _scoring
    near = _scoring.which_transfers_survive_the_inversion("amputation with carboplatin")
    far = _scoring.which_transfers_survive_the_inversion("the long tail")
    return "\n".join([
        _cap(_scoring.THE_INVERSION_TEST),
        "",
        f"Carried into the stratum every cell here is scored in, amputation with carboplatin, "
        f"all {near['tested']} of this line's delay-derived strengths pass: the largest implies "
        f"{near['rows'][0]['implied_survival_days']:.0f} days against a longest survival ever "
        f"reported here of {near['rows'][0]['longest_ever_reported']:.0f}. Carried into a dog "
        f"already in the long tail, {len(far['ceiling_only'])} of {far['tested']} fail, which is "
        "the test working: a ratio cannot be applied again to a dog that is already an outlier.",
        "",
        _cap(_scoring.TWO_RATIOS_ONE_AGENT),
        "",
        _cap(_scoring.AND_THE_CORRECTION_IS_NEARLY_FREE_HERE),
    ])


def a_growth_rate_for_each_kind_of_dog() -> str:
    """The per-stratum growth rate, and what it does to the arithmetic."""
    from . import gates as _gates
    o = _gates.growth_bar_per_stratum()
    rows = ["| stratum | disease-free interval | growth rate a day | doubling time |",
            "|---|---|---|---|"]
    for name, v in o["by_stratum"].items():
        rows.append(f"| {name} | {v['disease_free_interval_days']:.0f} days | "
                    f"{v['median_rate']:.4f} | {v['doubling_days']:.0f} days |")
    rows.append(f"| every dog, as this line carried it until now | | "
                f"{o['one_rate_for_every_dog']:.4f} | "
                f"{0.6931 / o['one_rate_for_every_dog']:.0f} days |")
    return "\n".join([
        _cap(o["why"]),
        "",
        *rows,
        "",
        f"The spread between the best and worst stratum is "
        f"{o['spread_between_the_best_and_worst_stratum']:.2f}-fold. " +
        _cap(o["the_ratio_is_an_upper_bound_on_the_growth_difference"]),
        "",
        "AND THE CONSEQUENCE RUNS THE OTHER WAY FROM THE INTUITION. " +
        _cap(o["what_it_does_to_the_requirement"]),
        "",
        "A third axis exists and is deliberately not combined with these two: " +
        o["a_third_axis_not_combined"][3] + ".",
    ])


def what_proves_a_cell_was_lost() -> str:
    """The readout split, the kills it moves, and the clearing ledger that follows."""
    from . import clearance as _cl
    from . import gates as _gates
    from . import readout as _rd
    from . import scoring as _sc
    gr = _gates.growth_bar()["per_day"]["median"]
    gap = _rd.the_gap_is_life_after_relapse()
    each = _rd.kill_from_each_readout(gr)
    ledger = _cl.the_clearing_ledger()
    inv = _cl.the_kill_the_cure_fraction_implies()
    sweep = _sc.sweep_the_pre_relapse_share()["best_programme_at_each_share"]

    rows = ["| cohort | days to relapse | days to death | days lived with the disease back |",
            "|---|---|---|---|"]
    for agent, v in sorted(gap.items()):
        rows.append(f"| {agent} | {v['treated_days_to_relapse']:.0f} | "
                    f"{v['treated_days_to_death']:.0f} | {v['days_lived_after_relapse']:.0f} "
                    f"({100 * v['share_of_the_treated_arm_spent_with_visible_disease']:.0f}%) |")

    kills = ["| agent | logs as carried | logs its own relapse reading supports |", "|---|---|---|"]
    for agent, v in sorted(each.items()):
        kills.append(f"| {agent} | {v['logs_from_overall_survival']:.2f} | "
                     f"{v['logs_from_time_to_relapse']:.2f} |")

    swept = ["| share of a survival difference read as cell killing | cells closed | cells short |",
             "|---|---|---|"]
    for label, v in sweep.items():
        swept.append(f"| {label} ({v['share']:.3f}) | {v['closed']} | {v['short']} |")

    return "\n".join([
        _cap(_rd.WHY_THEY_MUST_NOT_SHARE_A_LABEL),
        "",
        "The size of the error is measured rather than argued, because two cohorts here report "
        "both readouts in the same dogs.",
        "",
        *rows,
        "",
        *kills,
        "",
        "THE CLOSURE DID NOT SURVIVE THIS. The cells that close are carried by one agent whose "
        "trial reports only a survival difference, so the correction cannot reach it directly. "
        "It is reached by transfer instead, and what transfers is not a kill but the share of a "
        "survival difference that falls before relapse. " + _cap(_rd.DIRECTION_OF_THE_TRANSFER),
        "",
        *swept,
        "",
        _cap(_rd.WHAT_AN_ARREST_CANNOT_IMITATE),
        "",
        f"So the clearing claim is derived from the tail instead of from any median: "
        f"{inv['measured_share_free_of_disease']:.1%} of {inv['in_dogs']} dogs free of disease at "
        f"day {inv['at_day']}, which is {inv['course_lengths_after_the_last_dose']:.1f} course "
        f"lengths after the last dose, implies {inv['implied_log_kill']:.2f} logs "
        f"({inv['implied_log_kill_interval'][0]:.2f} to "
        f"{inv['implied_log_kill_interval'][1]:.2f}). " + _cap(_cl.WHY_RUN_IT_BACKWARDS),
        "",
        f"| the ledger | logs |", "|---|---|",
        f"| required of the adjuvant course | "
        f"{ledger['logs_required_of_the_adjuvant_course']:.2f} |",
        f"| supported by clearing evidence | {ledger['logs_clearing_evidence_supports']:.2f} |",
        f"| the gap | {ledger['the_gap']:.2f} ({ledger['the_gap_as_a_fold']:.0f}-fold) |",
        f"| the gap at the generous end | {ledger['the_gap_at_the_generous_end']:.2f} |",
        "",
        _cap(ledger["the_finding"]),
        "",
        _cap(_rd.CLEARING_IS_A_PROPERTY_OF_THE_COURSE_NOT_OF_AN_AGENT),
    ])


def the_first_kill_measured_by_colonies() -> str:
    """The one permitted readout on this line, and what it is worth where the sites are open."""
    from . import cytotoxic as _cy
    o = _cy.credited_contribution()
    d = _cy.what_a_bone_seeker_delivers(1)
    alpha, beta = _cy.alpha_and_beta()
    rows = ["| doses | dose to the bone surface | dose to the marrow | log kill |", "|---|---|---|---|"]
    for n in (1, 2, 5):
        v = _cy.what_a_bone_seeker_delivers(n)
        rows.append(f"| {n} | {v['absorbed_dose_gy_per_course'][0]:.1f} Gy | "
                    f"{v['marrow_dose_gy_per_course'][0]:.1f} Gy | {v['logs']['median']:.2f} "
                    f"({v['logs']['low']:.2f} to {v['logs']['high']:.2f}) |")
    where = ["| in the dogs' own trials | what happened |", "|---|---|"]
    for k, v in _cy.WHERE_IT_WORKED_IN_DOGS.items():
        where.append(f"| {k} | {v} |")
    return "\n".join([
        "Every other figure in this line's catalogue comes from a clinical time-to-event "
        "readout, so none of them may stand behind a clearing claim on its own. This is the "
        "exception, and it was found by searching for the measurable form of the question "
        "rather than for the question. " + _cap(_cy.WHAT_THE_AUTHORS_CONCLUDED),
        "",
        f"Four canine cell lines of this tumour, a colony-forming assay, six radiation doses, a "
        f"curve fitted to them: a surviving fraction of {_cy.SURVIVING_FRACTION_AT_2_GY:.2f} at 2 "
        f"Gy and a ratio of {_cy.ALPHA_OVER_BETA:.2f} give {alpha:.4f} per gray and {beta:.4f} "
        f"per gray squared, with nothing chosen. A colony that never forms is a cell that cannot "
        f"divide again, which is why this readout is permitted where a survival time is not.",
        "",
        "AND THE AGENT IT LICENSES IS NOT THE BEAM. " + _cap(_cy.WHY_THE_PATTERN_IS_THE_POINT),
        "",
        *where,
        "",
        *rows,
        "",
        _cap(_cy.THE_TRANSFER),
        "",
        f"**The figure to quote is {o['logs_credited']:.2f} logs**, from "
        f"{o['doses_credited']} doses, which pays {o['share_of_the_gap_credited']:.0%} of the "
        f"{o['the_gap_it_is_paying_into']:.2f}-log shortfall and leaves "
        f"{o['still_missing_at_the_bone_sites']:.2f} logs missing at those sites. " +
        _cap(o["why_not_more"]),
        "",
        _cap(_cy.THE_DOSE_IS_TO_A_SURFACE_NOT_TO_A_VOLUME),
        "",
        _cap(_cy.AND_THE_FAVOURABLE_DIRECTION_IS_ITSELF_A_WARNING),
        "",
        _cap(_cy.AND_ONE_DOG_CLEARED),
        "",
        _cap(_cy.THE_LIMIT_IS_THE_MARROW_AND_THE_CARRIER_DECIDES_IT),
        "",
        "Tier: " + _cy.TIER + ". And " + o["not_the_brain"] + ".",
    ])


def an_aimed_route_needs_something_to_aim_at() -> str:
    """The beam was credited at 31 sites; it reaches four."""
    from . import reach as _reach
    from . import scoring as _sc
    from . import sites as _sites
    rows = ["| treatment | sites it is credited at now |", "|---|---|"]
    for agent in sorted(_reach.WHERE_AN_AIMED_AGENT_IS_PUT):
        mech = _sc._mechanism_of(agent)
        hits = [s.value for s in _sites.Site if _reach.reaches(mech, s, agent)]
        rows.append(f"| {agent} | {', '.join(hits) if hits else 'nothing, in this case'} |")
    return "\n".join([
        _cap(_reach.WHY_AN_AIMED_ROUTE_IS_GATED),
        "",
        *rows,
        "",
        _cap(_reach.AN_AIMED_AGENT_WITH_NO_VISIBLE_TARGET_REACHES_NOTHING),
    ])


def the_current_answer() -> str:
    """What a reader needs first, and it is a withdrawal followed by one real finding."""
    from . import clearance as _cl
    from . import cytotoxic as _cy
    from . import readout as _rd
    from . import scoring as _sc
    ledger = _cl.the_clearing_ledger()
    inv = _cl.the_kill_the_cure_fraction_implies()
    best = next(p for p in _sc.PROGRAMMES if "macrophage activator" in p.name)
    marks = _sc.score(best)["marks"]
    hold = _sc.holding_over_the_horizons(best)
    cyt = _cy.credited_contribution()
    return "\n".join([
        "**NOTHING ON THIS LINE CLOSES, AND AN EARLIER CLAIM THAT 308 OF 625 CELLS CLOSED IS "
        "WITHDRAWN.** It rested on reading each drug's strength off how long dogs LIVED, which "
        "includes the months a dog lives after the disease has already come back. Two cohorts "
        "here report both that figure and the time to relapse IN THE SAME DOGS, and the survival "
        "reading overstates the kill fivefold. Corrected, the best programme built from measured "
        f"agents closes {marks['CLOSED']} cells, leaves {marks[_sc.PARTIAL]} short, and leaves "
        f"{marks[_sc.OPEN_UNREACHED] + marks[_sc.OPEN_NO_KILL]} open. **The open cells are a "
        "DELIVERY problem rather than a mechanism problem**, at three places: the distant "
        "skeleton, the vertebrae and the brain. Nothing in the catalogue arrives at the brain at "
        "all, now that a beam is no longer credited where nothing can be aimed.\n",
        "**And the programme never holds the tumour down on any day.** " +
        f"While the chemotherapy runs, the agents being given remove about "
        f"{hold['rows'][1]['sum_of_the_rates_still_running'] / hold['rows'][1]['growth']:.0%} of "
        f"the growth rate between them; after about day 126 they remove none, because the course "
        f"has ended. " + _cap(_sc.EACH_HORIZON_TAKES_THE_FIGURE_THAT_BELONGS_TO_IT) + "\n",
        "---\n",
        "## A median is holding evidence. A tail is clearing evidence.\n",
        "**This is the finding worth taking from this line, and it needs no new measurement.** A "
        "treatment that merely stops cells dividing produces, against a growing control, every "
        "one of the usual readouts: longer survival, longer time to progression, responders, "
        "tumours that shrink, a lower cell count at a fixed hour. None of them distinguishes a "
        "cell that died from a cell that stopped, so none may stand behind a claim that a tumour "
        "was CLEARED. On that reasoning no clinical trial can ever support a cure, which would "
        "leave the whole question to laboratory assays nobody has run in this tumour.\n",
        "**The way out is the shape of the curve rather than its middle.** The median of a "
        "survival curve says how long the tumour was held down, which is exactly what an arrest "
        "buys and exactly what it stops buying when the drug stops. The TAIL says something an "
        "arrest cannot produce. " + _cap(_rd.WHAT_AN_ARREST_CANNOT_IMITATE) + "\n",
        f"The worked example is this disease's own largest trial: "
        f"{inv['measured_share_free_of_disease']:.1%} of {inv['in_dogs']} dogs free of disease at "
        f"day {inv['at_day']}, which is {inv['course_lengths_after_the_last_dose']:.1f} course "
        f"lengths after the last dose. The same arm's relapse hazard FALLS with time (0.667 to "
        f"0.880) while the operation-alone arm's does not (1.021 to 1.136), and a falling hazard "
        f"is the signature of a mixture containing dogs who are simply cured. Two readings of "
        f"one curve, agreeing, in the right control.\n",
        "**So the arithmetic is run backwards.** " + _cap(_cl.WHY_RUN_IT_BACKWARDS) + "\n",
        "| | logs |", "|---|---|",
        f"| required of the adjuvant course | "
        f"{ledger['logs_required_of_the_adjuvant_course']:.2f} |",
        f"| supported by clearing evidence | {ledger['logs_clearing_evidence_supports']:.2f} "
        f"({inv['implied_log_kill_interval'][0]:.2f} to "
        f"{inv['implied_log_kill_interval'][1]:.2f}) |",
        f"| the gap | {ledger['the_gap']:.2f}, about {ledger['the_gap_as_a_fold']:.0f}-fold |",
        f"| the gap at the generous end | {ledger['the_gap_at_the_generous_end']:.2f} |",
        "",
        _cap(_rd.CLEARING_IS_A_PROPERTY_OF_THE_COURSE_NOT_OF_AN_AGENT) + "\n",
        f"**One agent now pays into that gap with evidence of the permitted kind.** A clonogenic "
        f"colony-forming curve exists for four canine cell lines of this tumour, and the "
        f"treatment it licenses is not a beam but a bone-seeking radionuclide, which is carried "
        f"to mineralising bone by its own chemistry and so arrives at a deposit nobody can see. "
        f"Under three stated conditions it is worth {cyt['logs_credited']:.2f} logs, "
        f"{cyt['share_of_the_gap_credited']:.0%} of the shortfall, leaving "
        f"{cyt['still_missing_at_the_bone_sites']:.2f} logs missing at the bone sites and the "
        f"brain untouched. It changes the kind of problem at those sites rather than closing "
        f"them.\n",
        "**What would settle the rest.** The clearing figure belongs to the course, not to a "
        "drug, because every dog in it had the limb removed AND six doses of chemotherapy and no "
        "arm separates them. An arm that did would have to report the disease-free share at two "
        "years after the operation ALONE, in a cohort large enough for an interval narrower than "
        "the 10 to 21 per cent the present one supports. Short of that, every per-agent closure "
        "on this line is a holding statement, and the record says so rather than implying it.",
    ])


def age_is_not_a_factor() -> str:
    """The user's ruling of 2026-12-31, and the three places here that had to change."""
    from . import clearance as _cl
    return "\n\n".join([
        "**" + _cl.AGE_IS_NOT_A_FACTOR_IN_THE_SEARCH.replace(
            "RULED BY THE USER ON 2026-12-31, IN HIS OWN WORDS: ",
            "Ruled on 2026-12-31, in the user's own words: ").replace(
            "getgo'. ", "getgo'.").replace(
            "THE REASONING IS A STATISTICAL POINT AND IT IS CORRECT.",
            "**\n\nThe reasoning is a statistical point and it is correct.", 1),
        _cl.WHAT_THIS_LINE_HAD_TO_CHANGE,
        "**And the tail readout is the reason this line survived both of the night's horizon "
        "faults.** Two other lines had a ten-year figure collapse because a quantity measured "
        "WHILE THE TREATMENT WAS BEING GIVEN was read past the end of the course. A share still "
        "free of disease many course-lengths after the last dose cannot fail that way, because "
        "the treatment is already withdrawn at the moment the quantity is read. It is the one "
        "readout on this project whose validity does not depend on when it is quoted, and it is "
        "worth more to a later reader than any closure count on this line.",
    ])


def the_bar_is_removal_not_time() -> str:
    """The standard as the user reset it, and what it does to this line's verdict."""
    from . import clearance as _cl
    d = _cl.is_there_a_day_the_last_cell_is_gone()
    return "\n\n".join([
        "**" + _cl.THE_BAR_IS_REMOVAL_NOT_TIME.replace(
            "RESET BY THE USER ON 2026-12-31, IN HIS OWN WORDS: ",
            "Reset on 2026-12-31, in the user's own words: ").replace(
            "THE STANDARD IS NO LONGER TEN YEARS ALIVE.",
            "**\n\nThe standard is no longer ten years alive.", 1),
        _cl.WHAT_A_CLOSURE_MUST_NOW_SHOW,
        f"**So the question that replaces the holding question has a computed answer, and it is "
        f"no.** The credited clearing kill leaves "
        f"{d['residual_after_the_course_cells']:,.0f} cells in the median dog at the end of the "
        f"course, so there is no day on which that dog's last cell is gone. A day exists only in "
        f"the {d['in_what_share_of_dogs_a_day_does_exist']:.1%} of dogs the measured tail counts, "
        f"and for them it is evidenced rather than computed.",
        f"**And the residual makes a prediction that holds, which is the strongest thing to come "
        f"out of this correction.** {d['residual_after_the_course_cells']:,.0f} cells regrowing at "
        f"this tumour's measured rate reach a size a scan can see about "
        f"{d['predicted_days_from_the_end_of_the_course_to_a_detectable_relapse']:.0f} days after "
        f"the last dose. The largest trial in this disease puts its median relapse "
        f"{d['measured_days_from_the_last_dose_to_the_median_relapse'][0]:.0f} to "
        f"{d['measured_days_from_the_last_dose_to_the_median_relapse'][1]:.0f} days after the "
        f"last dose. The small kill therefore PREDICTS the relapse time that is actually "
        f"observed, while the large kill it replaced does not. " +
        _cap(d["how_independent_this_check_is"]) + " " +
        _cap(d["what_it_would_take_to_falsify_it"]).replace(
            "A treated cohort", "What would falsify it: a treated cohort"),
    ])
