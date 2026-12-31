# Report 487 — the `claude/*` branches: what is unique, what is safe to delete

Same method as report 486, run over every `claude/*` branch on the remote, because the last two
times this question came up the quick answer was incomplete in a different way each time (first
the generator, then the commit messages).

## Result

| branch | unique commits | files at tip | blobs nowhere else | open PR | verdict |
|---|---|---|---|---|---|
| `claude/project-thread-6m9t4w` | 13 | 1,104 | **32** | 10 (draft) | **keep** — sole copy of reports 483–487, the map and dossier generators, `THE_TWO_VERDICTS.md` |
| `claude/gallant-goldberg-opvtyp` | 0 | 1,084 | 0 | 9 (ready) | **keep** — the platform's own branch and PR 10's base |
| `claude/project-thread-vxqk8n` | 1 | 73 | **2** | 14 (draft) | **keep** — sole copy of `tools/branch_map.py` and its test; thread active |
| `claude/project-thread-akpnzf` | 0 | 200 | 0 | none | **hold** — content safe, but it is a live thread's own branch |
| `claude/canine-onc-platform` | 0 | 104 | 0 | 8 (draft) | **delete** — wholly contained in `gallant-goldberg-opvtyp` |
| `claude/add-claude-md-working-agreements` | 12 | 72 | 0 | 6 (draft) | **delete**, once the messages below are preserved |

Deleting a branch auto-closes its pull request, so PR 8 and PR 6 close with them. PR 8 loses
nothing: PR 9 contains all of it.

## The combined-delete check, which the per-branch one does not cover

A blob shared by two doomed branches and nothing else survives a per-branch check and dies in a
batch delete. So the delete set was also tested as a whole, against the keep set only, over all
history rather than the tips:

```
KEEP=$(git for-each-ref --format='%(refname)' refs/remotes/origin \
  | grep -v -E 'origin/(claude/add-claude-md-working-agreements|claude/canine-onc-platform|claude/project-thread-akpnzf)$')
git rev-list --objects $KEEP | awk '{print $1}' | sort -u > /tmp/keep.txt
git rev-list --objects origin/claude/add-claude-md-working-agreements \
  origin/claude/canine-onc-platform origin/claude/project-thread-akpnzf \
  | awk 'NF>1{print $1}' | sort -u | comm -23 - /tmp/keep.txt | wc -l
```

**0.** Not one object, in any of the three, at any point in their history, is unreachable from the
branches that stay.

## Why `akpnzf` is "hold" and not "delete"

Its tip is the same commit as `project/bladder`, so no content is at stake. But each thread is
assigned a `claude/project-thread-*` branch to develop on, and that thread pushed sixteen minutes
before this check. Deleting a branch a live session may still push to buys nothing and can
confuse it. It costs nothing to leave until the line finishes.

## The 12 commit messages on `claude/add-claude-md-working-agreements`

4,030 bytes, and the branch's files are all reachable elsewhere. Their substance is largely in
`CLAUDE.md` itself, which states each rule with the user's own words and keeps the numbered list
of failures behind them. What the messages add is the **date** each rule was adopted and the
session that adopted it — provenance `CLAUDE.md` does not carry. Preserved here, so the answer is
an unqualified yes rather than a judgement about whether they mattered.


### `d7e1cac` — 2026-09-30

```
Add CLAUDE.md: working agreements so settled context is not dropped across threads

Same file as on every other branch (byte-identical, so merges stay conflict-free). Records the
recurring failures, the rules that prevent them, the user's standing standards, and a map of what
lives on which branch.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FHFnR3Hi9Q167rT9d4HGVv

```

### `abcc2df` — 2026-09-30

```
CLAUDE.md: correct the codex branch's PR reference (PR #5 is open; PR #2 is the closed one)

Found by checking the branch map against the actual pull request list. Applied to every branch
so the file stays byte-identical.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FHFnR3Hi9Q167rT9d4HGVv

```

### `6662b3d` — 2026-09-30

```
CLAUDE.md: record the user's standard that scientifically sound transfers are acceptable (graded TRANSFERRED)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FHFnR3Hi9Q167rT9d4HGVv

```

### `f98b52a` — 2026-09-30

```
Claude.md: add lesson - enumerate the candidate universe before claiming a search is complete

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FHFnR3Hi9Q167rT9d4HGVv

```

### `2198c6f` — 2026-10-01

```
CLAUDE.md: add lesson - scope findings to the case under analysis; check the record by DOI

The user corrected a report that headlined a disseminated-HS finding when the
case is primary intracranial (non-disseminated) HS. The same report labelled
findings new that docs/CONSOLIDATED_REPORT.md already cited by DOI. Adds
failure 6 and rule 10.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01GMvNSFLkDXcQCygLBWd5bo

```

### `f81994e` — 2026-10-01

```
CLAUDE.md: add rule 11 - never report "no measurement exists" as an open gap

The user's bar is real data OR a rigorous model, with a justified transfer
acceptable. A gap-closure summary nonetheless ended with a list of "unmeasured
in the dog" items, every one of which had a written transfer or derivation
behind it, while the one genuinely unbacked number (an uncited growth-rate bar)
was buried among them. Adds failure 7 and rule 11.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01GMvNSFLkDXcQCygLBWd5bo

```

### `52b79ce` — 2026-10-01

```
CLAUDE.md: add rule 12 - report closure as a decidable conjunction, never as odds

The user: "I don't want odds of achieving 10 years, the whole point about
looking at all mechanisms and escapes is to not leave it to odds." A
probability is the right output only when failure modes are unenumerated.
The headline is now deterministic_closure.conjunction(); emergence.py's
P(10-year) is a sensitivity statement and must not be quoted as the verdict.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01GMvNSFLkDXcQCygLBWd5bo

```

### `372653e` — 2026-10-02

```
CLAUDE.md: add failure 8 and rule 13 - build programs from existing agents; exclude classes only for stated scientific reasons

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FHFnR3Hi9Q167rT9d4HGVv

```

### `b3e90c9` — 2026-10-02

```
CLAUDE.md: sync to latest (failure 9, rule 14)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FHFnR3Hi9Q167rT9d4HGVv

```

### `94f2995` — 2026-10-02

```
CLAUDE.md: sync (rule 13 near-future agents count)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FHFnR3Hi9Q167rT9d4HGVv

```

### `fdc39e3` — 2026-10-03

```
CLAUDE.md: sync all branches (merge of concurrent edits: HSA failure 10 / rule 11 audit rule, lymphoma near-future rule 13); fix duplicated phrase

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FHFnR3Hi9Q167rT9d4HGVv

```

### `12d819e` — 2026-11-01

```
CLAUDE.md: failure 11 / rule 15 (cross-compound transfers need a written comparison and a direction) -- sync from lymphoma branch

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FHFnR3Hi9Q167rT9d4HGVv

```
