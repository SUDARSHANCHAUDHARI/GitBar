#!/usr/bin/env python3
"""
gitbar_refresh.py — GitBar background refresher (SudarshanTechLabs)

Scans every repo under --root for dirty/ahead state (repos whose .git changed within --days
are listed first) and writes status.json, so the SwiftBar plugin renders instantly. Stdlib only (git). Run on a schedule
or let the plugin trigger it.

Usage: python3 gitbar_refresh.py [--days 14] [--root PATH]
Without --root, the folder is read from root.txt next to status.json.
"""
import os
import re
import sys
import json
import time
import argparse
import subprocess
from pathlib import Path

STORE = Path.home() / "Library" / "Application Support" / "GitBar"
STATUS = STORE / "status.json"
ROOT_CONF = STORE / "root.txt"
PRUNE = {"node_modules", "build", ".gradle", "DerivedData", "Pods", ".next", "dist"}


def git(repo, args):
    # scanned repos may be untrusted: never let their .git/config start an fsmonitor command,
    # and don't take index locks (or rewrite the index) behind the user's back
    cmd = ["git", "-c", "core.fsmonitor=false", "--no-optional-locks", "-C", str(repo)] + args
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=20).stdout
    except (subprocess.TimeoutExpired, OSError):
        return ""


def active_repos(root: Path, days: int):
    # every repo is returned: .git mtime misses working-tree edits, so days only orders the list
    cutoff = time.time() - days * 86400
    repos = []
    for dp, dn, _ in os.walk(root):
        if (Path(dp) / ".git").exists():
            try:
                mtime = (Path(dp) / ".git").stat().st_mtime
            except OSError:
                mtime = 0
            repos.append((mtime < cutoff, Path(dp)))
            dn[:] = []
            continue
        dn[:] = [d for d in dn if d not in PRUNE and not d.startswith(".")]
    return [repo for _, repo in sorted(repos)]


def configured_root():
    try:
        return ROOT_CONF.read_text().strip()
    except OSError:
        return ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=14)
    ap.add_argument("--root", default="", help=f"folder that holds your repos (default: read from {ROOT_CONF})")
    a = ap.parse_args()
    root = Path(a.root or configured_root()).expanduser()
    if not (a.root or configured_root()) or not root.is_dir():
        sys.exit(f"  ✗ no repos folder: pass --root, or write its path in {ROOT_CONF}")
    rows = []
    for repo in active_repos(root, a.days):
        st = git(repo, ["status", "--porcelain=v1", "-b"])
        if not st:
            continue
        lines = st.splitlines()
        dirty = len([l for l in lines[1:] if l.strip()])
        head = lines[0] if lines else ""
        ahead = 0
        m = re.search(r"\[ahead (\d+)", head)
        if m:
            ahead = int(m.group(1))
        elif "..." not in head:
            # no upstream: the header has no ahead count, so count commits on no remote
            n = git(repo, ["rev-list", "--count", "HEAD", "--not", "--remotes"]).strip()
            ahead = int(n) if n.isdigit() else 0
        if dirty or ahead:
            rows.append({"name": repo.name, "dirty": dirty, "ahead": ahead})
    STORE.mkdir(parents=True, exist_ok=True)
    # write then rename, so the plugin never reads a half-written file
    tmp = STATUS.with_name(f"{STATUS.name}.{os.getpid()}.tmp")
    tmp.write_text(json.dumps({"repos": rows, "at": time.time()}))
    os.replace(tmp, STATUS)
    print(f"  {len(rows)} repos with changes written to {STATUS}")


if __name__ == "__main__":
    main()
