import importlib.util
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

SPEC = importlib.util.spec_from_file_location(
    "branch_map", Path(__file__).parents[1] / "tools" / "branch_map.py")
bm = importlib.util.module_from_spec(SPEC)
sys.modules["branch_map"] = bm
SPEC.loader.exec_module(bm)


@pytest.fixture
def repo(tmp_path):
    def run(*args):
        subprocess.run(["git", "-C", str(tmp_path), "-c", "user.name=t", "-c", "user.email=t@t",
                        "-c", "commit.gpgsign=false", *args], check=True, capture_output=True)

    def branch(name, start, commits=1):
        run("checkout", "-q", "-B", "work", start)
        for i in range(commits):
            run("commit", "-q", "--allow-empty", "-m", f"{name} {i}")
        run("update-ref", f"refs/remotes/origin/{name}", "HEAD")

    run("init", "-q")
    run("commit", "-q", "--allow-empty", "-m", "base")
    run("update-ref", "refs/remotes/origin/main", "HEAD")
    branch("project/spleen", "origin/main", 3)
    branch("project/lymph-node", "origin/project/spleen~1", 2)
    return tmp_path, branch


def tree(path):
    root, nodes = bm.read_tree(str(path), [])
    return root, nodes, {n.label: n for n in nodes}


def test_a_line_without_a_branch_is_shown_as_planned(repo):
    root, nodes, by = tree(repo[0])
    assert by["Bone"].branch is None and by["Bone"].parent is by["Spleen"]
    out = bm.page(root, nodes, datetime.now(timezone.utc))
    assert out.count("No branch on GitHub yet") == sum(n.branch is None for n in nodes)


def test_fork_point_and_counts_come_from_git(repo):
    _, _, by = tree(repo[0])
    node = by["Lymph node"]
    assert (node.parent, node.own, node.parent_since) == (by["Spleen"], 2, 1)


def test_git_overrides_the_planned_parent_once_a_branch_exists(repo):
    path, branch = repo
    branch("project/bone", "origin/project/lymph-node")
    branch("claude/project-thread-akpnzf", "origin/project/spleen")
    _, _, by = tree(path)
    assert by["Bone"].parent is by["Lymph node"] and by["Bone"].own == 1
    assert by["Bladder"].branch == "claude/project-thread-akpnzf"


def test_an_unknown_branch_is_not_dropped(repo):
    path, branch = repo
    branch("something-new", "origin/main")
    _, nodes, _ = tree(path)
    assert "something-new" in {n.branch for n in nodes}


def test_the_page_refuses_a_disease_name(repo):
    root, nodes, by = tree(repo[0])
    by["Spleen"].label = "Anyoma"
    with pytest.raises(RuntimeError):
        bm.page(root, nodes, datetime.now(timezone.utc))


def test_a_thread_copy_is_named_after_its_line(repo):
    path, branch = repo
    branch("project/bladder", "origin/project/spleen")
    branch("claude/project-thread-akpnzf", "origin/project/bladder", 0)
    _, _, by = tree(path)
    assert by["Bladder"].branch == "project/bladder"
    assert by["Bladder thread copy"].own == 0


def test_a_deleted_branch_is_reported_only_if_no_branch_holds_it(repo):
    path, branch = repo
    branch("old/lost", "origin/main")
    lost = bm.git(str(path), "rev-parse", "origin/old/lost")
    kept = bm.git(str(path), "rev-parse", "origin/project/spleen~1")
    bm.git(str(path), "update-ref", "-d", "refs/remotes/origin/old/lost")
    prs = [{"number": n, "state": "closed", "merged_at": None, "head": {"ref": ref, "sha": sha}}
           for n, ref, sha in ((1, "old/lost", lost), (2, "old/kept", kept))]
    root, nodes = bm.read_tree(str(path), prs)
    deleted = bm.gone(str(path), prs, nodes)
    assert [p["number"] for p in deleted] == [1]
    assert "old/lost" in bm.page(root, nodes, datetime.now(timezone.utc), deleted)
