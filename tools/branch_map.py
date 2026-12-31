"""Build the branch map page from the repository itself.

    python tools/branch_map.py --out branch_map.html

Branches, tips, fork points and commit counts come from git; pull request states come from
GitHub through ``gh``. Nothing about a branch's state is typed here. What is typed, because
git cannot know it, is each line's label, the owner's decision about merging, and the parent a
line's thread announced before it had a branch. That last one is drawn dashed, and is ignored
as soon as the branch exists.

Git records that two branches share a commit, not which of them left the other. ``ORDER``
settles that: a branch's parent is the closest branch that comes before it.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import subprocess
from collections.abc import Sequence
from dataclasses import dataclass, field
from datetime import datetime, timezone

SLUG = "weston-wang/canine-genome-dsp"
REPO_URL = f"https://github.com/{SLUG}"
MAIN = "main"
PLATFORM = "claude/gallant-goldberg-opvtyp"
PORTS = "claude/project-thread-6m9t4w"


@dataclass(frozen=True)
class Line:
    label: str
    planned_parent: str | None = None  # None: one of the three original lines
    working: str | None = None  # thread branch the line is being built on, where known

    @property
    def branch(self) -> str:
        return "project/" + self.label.lower().replace(" ", "-")

    @property
    def status_doc(self) -> str:
        return "docs/" + self.label.upper().replace(" ", "_") + "_STATUS.md"


LINES = [
    Line("Histiocyte"),
    Line("Spleen"),
    Line("Lymph node"),
    Line("Blood", "Lymph node"),
    Line("Bone", "Spleen", "claude/project-thread-0ltxpy"),
    Line("Mammary", "Spleen"),
    Line("Oral", "Spleen"),
    Line("Soft tissue", "Spleen", "claude/project-thread-lb5rgt"),
    Line("Mast cell", "Lymph node"),
    Line("Bladder", "Spleen", "claude/project-thread-akpnzf"),
]
LABELS = {
    MAIN: "main",
    "claude/canine-onc-platform": "Platform, first version",
    PLATFORM: "22-disease platform",
    PORTS: "Platform ports",
    "platform/histiocyte": "Platform view: Histiocyte",
    "platform/spleen": "Platform view: Spleen",
    "platform/lymph-node": "Platform view: Lymph node",
    "claude/add-claude-md-working-agreements": "Working rules",
    "claude/project-thread-vxqk8n": "This map’s script",
}
ORDER = [MAIN, "claude/canine-onc-platform", PLATFORM, PORTS, "platform/histiocyte",
         "platform/spleen", "platform/lymph-node", *(line.branch for line in LINES[:3])]


@dataclass
class Node:
    label: str
    branch: str | None = None
    tip: str = ""
    when: int = 0
    parent: Node | None = None
    fork: str = ""
    fork_when: int = 0
    own: int = 0
    parent_since: int = 0
    unique: int = 0
    line: Line | None = None
    prs: list[dict] = field(default_factory=list)
    children: list[Node] = field(default_factory=list)


def git(repo: str, *args: str) -> str:
    done = subprocess.run(["git", "-C", repo, *args], check=True, capture_output=True, text=True)
    return done.stdout.strip()


def count(repo: str, *revs: str) -> int:
    return int(git(repo, "rev-list", "--count", *revs))


def contains(repo: str, sha: str, ref: str) -> bool:
    """Whether ``ref`` contains ``sha``. A commit this clone does not hold is in no branch."""
    done = subprocess.run(["git", "-C", repo, "merge-base", "--is-ancestor", sha, ref],
                          capture_output=True)
    return done.returncode == 0


def pull_requests() -> list[dict]:
    found: list[dict] = []
    for page in range(1, 50):
        url = f"repos/{SLUG}/pulls?state=all&per_page=100&page={page}"
        out = subprocess.run(["gh", "api", url], check=True, capture_output=True, text=True)
        batch = json.loads(out.stdout)
        found += batch
        if len(batch) < 100:
            return found
    raise RuntimeError("more pull requests than expected")


def read_tree(repo: str, prs: list[dict], remote: str = "origin") -> tuple[Node, list[Node]]:
    """Return the root node (main) and every node, including lines with no branch yet."""
    prefix = f"refs/remotes/{remote}/"
    rows = git(repo, "for-each-ref", "--format=%(refname) %(objectname) %(committerdate:unix)",
               prefix).splitlines()
    tips = {}
    for row in rows:
        ref, sha, when = row.split()
        name = ref.removeprefix(prefix)
        if name != "HEAD":
            tips[name] = (sha, int(when))
    if MAIN not in tips:
        raise RuntimeError("no main branch: fetch the remote first")

    line_of: dict[str, Line] = {}
    for line in LINES:
        options = [line.branch, line.working]
        options += [b for b in tips if b.startswith("claude/project-thread-") and b not in LABELS
                    and git(repo, "ls-tree", "--name-only", tips[b][0], line.status_doc)]
        found = next((b for b in options if b in tips), None)
        if found:
            line_of[found] = line

    names = [b for b in ORDER if b in tips]
    names += sorted((b for b in tips if b not in names), key=lambda b: (b not in line_of, b))
    nodes: dict[str, Node] = {}
    for name in names:
        sha, when = tips[name]
        line = line_of.get(name)
        copied = next((x.label for x in LINES if x.working == name), None)
        fallback = f"{copied} thread copy" if copied else "Other branch"
        label = line.label if line else LABELS.get(name, fallback)
        node = Node(label, name, sha, when, line=line)
        if nodes:
            closest = min(nodes.values(), key=lambda p: count(repo, sha, f"^{p.tip}"))
            node.parent = closest
            node.fork = git(repo, "merge-base", sha, closest.tip)
            node.fork_when = int(git(repo, "log", "-1", "--format=%ct", node.fork))
            node.own = count(repo, sha, f"^{closest.tip}")
            node.parent_since = count(repo, closest.tip, f"^{sha}")
            closest.children.append(node)
        node.unique = count(repo, sha, *(f"^{t}" for b, (t, _) in tips.items() if b != name))
        nodes[name] = node

    for pr in prs:
        head = pr["head"]["ref"]
        if head in nodes:
            nodes[head].prs.append(pr)
            continue
        # The head branch was renamed or deleted: credit the one line that holds its commits.
        holders = [n for n in nodes.values() if n.branch and n.branch.startswith("project/")
                   and contains(repo, pr["head"]["sha"], n.tip)]
        originals = [n for n in holders if n.line and n.line.planned_parent is None]
        if originals:
            min(originals, key=lambda n: count(repo, n.tip, f"^{pr['head']['sha']}")).prs.append(pr)

    by_label = {n.line.label: n for n in nodes.values() if n.line}
    result = list(nodes.values())
    for line in LINES:
        if line.label not in by_label:
            parent = by_label.get(line.planned_parent or "", nodes[MAIN])
            node = Node(line.label, parent=parent, line=line)
            parent.children.append(node)
            by_label[line.label] = node
            result.append(node)
    return nodes[MAIN], result


def gone(repo: str, prs: list[dict], nodes: list[Node]) -> list[dict]:
    """Closed pull requests whose branch was deleted and whose commits no branch still holds."""
    live = [n for n in nodes if n.branch]
    return [pr for pr in prs if pr["state"] == "closed" and not pr["merged_at"]
            and pr["head"]["ref"] not in {n.branch for n in live}
            and not any(contains(repo, pr["head"]["sha"], n.tip) for n in live)]


def day(ts: int) -> str:
    d = datetime.fromtimestamp(ts, timezone.utc)
    return f"{d.day} {d:%b}"


def minute(ts: int) -> str:
    return f"{day(ts)}, {datetime.fromtimestamp(ts, timezone.utc):%H:%M}"


def plural(n: int, word: str) -> str:
    return f"{n:,} {word}{'' if n == 1 else 's'}"


def status(node: Node) -> str:
    opened = [p for p in node.prs if p["state"] == "open"]
    closed = sorted(p["number"] for p in node.prs if p["state"] == "closed" and not p["merged_at"])
    if opened:
        said = f"PR {opened[0]['number']} open" + (", draft" if opened[0]["draft"] else "")
    elif closed:
        said = f"PR{'s' if len(closed) > 1 else ''} {', '.join(map(str, closed))} closed unmerged"
    else:
        said = "No PR"
    if node.line:
        return f"Stays unmerged. {said}"
    if (node.branch or "").startswith("platform/"):
        return f"Yours to delete. {said}"
    return said


def family(node: Node) -> str:
    if node.line:
        while node.line and node.line.planned_parent and node.parent:
            node = node.parent
        return {"Histiocyte": "hs", "Spleen": "sp", "Lymph node": "ln"}.get(node.label, "ink")
    if "platform" in node.label.lower():
        return "pl"
    return "ru"


def rank(node: Node) -> tuple[int, int]:
    """Lines first, then the platform, then the rest. Real branches come before planned ones."""
    if node.line:
        return (0, [x.label for x in LINES].index(node.line.label) + (100 if not node.branch else 0))
    return (1 if family(node) == "pl" else 2, 0)


STEP, X0, WIDTH = 20, 14, 390


def draw(root: Node) -> str:
    rails: list[str] = []
    dots: list[str] = []
    words: list[str] = []
    y = 8

    def visit(node: Node, depth: int) -> int:
        nonlocal y
        x, top = X0 + depth * STEP, y + 16
        colour = f"var(--{family(node)})" if node.parent else "var(--ink)"
        text: list[tuple[str, str]] = [("t", node.label)]
        if node.branch:
            if node.parent:
                text.append(("c", node.branch))
                text.append(("", f"Left {node.parent.label} at {node.fork[:8]}, {day(node.fork_when)}"))
            text.append(("", f"Now at {node.tip[:8]}, {minute(node.when)}"))
            if node.parent:
                since = f"{node.parent_since:,} there since" if node.parent_since else "none there since"
                text.append(("", f"{plural(node.own, 'commit')} here, {since}"))
                text.append(("s", status(node)))
        else:
            text.append(("s", "No branch on GitHub yet"))
            text.append(("", f"Planned from {node.parent.label}. Stays unmerged."))
        tx, ty = x + 16, top + 5
        for kind, value in text:
            safe = html.escape(value)
            fill = f' style="fill:{colour}"' if kind in ("t", "s") else ""
            if kind == "c":
                safe = f'<a href="{REPO_URL}/tree/{html.escape(node.branch or "")}">{safe}</a>'
            words.append(f'<text x="{tx}" y="{ty}" class="{kind}"{fill}>{safe}</text>')
            ty += 18
        y = ty + 10
        hollow = "" if node.branch else ' stroke-dasharray="3 3"'
        inside = colour if node.branch else "var(--bg)"
        dots.append(f'<circle cx="{x}" cy="{top}" r="6" fill="{inside}" stroke="{colour}" '
                    f'stroke-width="2.5"{hollow}/>')
        last = top
        for child in sorted(node.children, key=rank):
            at = visit(child, depth + 1)
            tint, dash = f"var(--{family(child)})", "" if child.branch else ' stroke-dasharray="4 4"'
            rails.append(f'<path d="M{x} {at - 18}Q{x} {at} {x + STEP - 7} {at}" '
                         f'stroke="{tint}"{dash}/>')
            last = at - 18
        if last > top:
            rails.insert(0, f'<path d="M{x} {top}V{last}" stroke="{colour}"/>')
        return top

    visit(root, 0)
    return (f'<svg viewBox="0 0 {WIDTH} {y}" role="img" aria-label="Branch lineage. Each branch is '
            f'drawn under the branch it left; dashed branches do not exist yet.">'
            f'<g fill="none" stroke-width="4">{"".join(rails)}</g>{"".join(dots)}{"".join(words)}</svg>')


def page(root: Node, nodes: list[Node], built: datetime, deleted: Sequence[dict] = ()) -> str:
    lines = [n for n in nodes if n.line]
    first = [n for n in lines if n.line and n.line.planned_parent is None]
    new = [n for n in lines if n not in first]
    waiting = [n for n in new if not n.branch]
    views = [n for n in nodes if (n.branch or "").startswith("platform/")]
    if waiting:
        pushed = (f"None of the {len(new)} new lines has a branch on GitHub yet"
                  if len(waiting) == len(new) else
                  f"{len(new) - len(waiting)} of the {len(new)} new lines have a branch on GitHub")
    else:
        pushed = f"All {len(new)} new lines have a branch on GitHub"
    notes = ["<li><b>Lines stay unmerged.</b> That is your standing decision, and why the first "
             "three lines’ pull requests were closed. It covers the new lines too.</li>"]
    if views:
        lost = "; ".join(f"{html.escape(n.label.split(': ')[-1])} {n.unique}" for n in views)
        notes.append(f"<li><b>The {len(views)} platform views are yours to delete.</b> Commits that "
                     f"exist on no other branch: {lost}. Deleting a view drops those.</li>")
    if deleted:
        rows = "; ".join(f"<code>{html.escape(p['head']['ref'])}</code> (PR {p['number']})"
                         for p in sorted(deleted, key=lambda p: p["number"]))
        notes.append(f"<li><b>Deleted from GitHub:</b> {rows}. No branch holds their last commits "
                     "now, but each closed pull request still shows them.</li>")
    # A PR whose commits are all on a later branch is redundant, unless that branch is itself
    # waiting to merge into it.
    targets = {p["base"]["ref"] for n in nodes for p in n.prs if p["state"] == "open"}
    for n in nodes:
        opened = [p for p in n.prs if p["state"] == "open"]
        if opened and n.parent and not n.unique and n.children and n.branch not in targets:
            notes.append(f"<li><b>PR {opened[0]['number']} is redundant.</b> Everything on "
                         f"{html.escape(n.label)} is already on a later branch.</li>")
    out = TEMPLATE
    for key, value in {
        "HEAD": f"{len(first)} lines built, {len(new)} started",
        "LEDE": f"{pushed}. main last changed on {day(root.when)}.",
        "DASHED": " Dashed means planned, with no branch yet." if waiting else "",
        "SVG": draw(root),
        "NOTES": "".join(notes),
        "BUILT": f"{built.day} {built:%B %Y, %H:%M} UTC",
    }.items():
        out = out.replace(f"@@{key}@@", value)
    # The owner's rule: organ labels only, never a disease name, on anything published.
    named = re.findall(r"\b\w{2,}omas?\b|\bleuk\w*", re.sub(r"<[^>]*>", " ", out), re.I)
    if named or "@@" in out:
        raise RuntimeError(f"refusing to write the page: {named or 'unfilled field'}")
    return out


TEMPLATE = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>canine-genome-dsp repo map</title>
<meta name="claude:search" content="A phone-friendly branch diagram of the canine-genome-dsp repository. Lines show which branch each one left, where it diverged, its current tip and pull request state. Lines that have no branch yet are dashed. Similar to a git graph or family tree.">
<link href="https://fonts.googleapis.com/css2?family=Libre+Franklin:wght@400;600;800&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#ffe3dc,#1c1512);--ink:light-dark(#1a1817,#f7e9e4);--hs:light-dark(#990f3d,#ff7fa5);--ln:light-dark(#0b6771,#5fd0da);--sp:light-dark(#a03d00,#ff9d5c);--pl:light-dark(#4b3aa8,#b3a5ff);--ru:light-dark(#62544e,#b8a79f)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Libre Franklin",system-ui,sans-serif;overflow-x:clip}
main{max-width:560px;margin:auto;padding:24px 0 56px}
h1{font-size:34px;line-height:1.05;font-weight:800;margin:0 16px 10px}
h2{font-size:24px;line-height:1.15;font-weight:800;margin:36px 16px 8px}
p{margin:0 16px 12px}ul{margin:0 16px;padding:0;list-style:none}
li{padding:10px 0;border-top:1px solid color-mix(in srgb,var(--ink) 22%,transparent)}
svg{width:100%;height:auto;display:block;margin-top:18px}
svg text{font-family:inherit;font-size:13px;fill:var(--ink)}svg .t{font-size:17px;font-weight:800}
svg .c{font:600 12px ui-monospace,Menlo,monospace}svg .s{font-weight:600}
svg a{text-decoration:underline;text-underline-offset:2px}
.m{font-size:14px;margin-top:20px}code{font:13px ui-monospace,Menlo,monospace}
</style></head><body><main>
<h1>@@HEAD@@</h1>
<p>@@LEDE@@ Each branch hangs from the one it left.@@DASHED@@</p>
@@SVG@@
<h2>What stays apart</h2>
<ul>@@NOTES@@</ul>
<p class="m">Read from git and GitHub on @@BUILT@@. All times are UTC. Rebuild with <code>tools/branch_map.py</code>.</p>
</main></body></html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo", default=".")
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    git(args.repo, "fetch", "--quiet", "--prune", "origin", "+refs/heads/*:refs/remotes/origin/*")
    prs = pull_requests()
    root, nodes = read_tree(args.repo, prs)
    with open(args.out, "w", encoding="utf-8") as handle:
        handle.write(page(root, nodes, datetime.now(timezone.utc),
                          gone(args.repo, prs, nodes)))
    for n in nodes:
        left = f"{n.parent.label} @ {n.fork[:8] or 'planned'}" if n.parent else "-"
        print(f"{n.label:28} {n.branch or 'NO BRANCH':42} {n.tip[:8]:9} {left}")


if __name__ == "__main__":
    main()
