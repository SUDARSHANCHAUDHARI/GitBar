#!/usr/bin/env python3
"""
gitbar_refresh.py — GitBar background refresher (SudarshanTechLabs)   [UNVERIFIED live]

Scans recently-active repos (modified within N days) for dirty/ahead state and writes
status.json, so the SwiftBar plugin renders instantly. Stdlib only (git). Run on a schedule
or let the plugin trigger it.

Usage: python3 gitbar_refresh.py [--days 14] [--root PATH]
"""
import os
import sys
import json
import time
import argparse
import subprocess
from pathlib import Path

STORE = Path.home() / "Library" / "Application Support" / "GitBar"
STATUS = STORE / "status.json"
PRUNE = {"node_modules", "build", ".gradle", "DerivedData", "Pods", ".next", "dist"}


def git(repo, args):
    return subprocess.run(["git", "-C", str(repo)] + args, capture_output=True, text=True).stdout


def active_repos(root: Path, days: int):
    cutoff = time.time() - days * 86400
    repos = []
    for dp, dn, _ in os.walk(root):
        if (Path(dp) / ".git").exists():
            try:
                if (Path(dp) / ".git").stat().st_mtime >= cutoff:
                    repos.append(Path(dp))
            except OSError:
                pass
            dn[:] = []
            continue
        dn[:] = [d for d in dn if d not in PRUNE and not d.startswith(".")]
    return repos


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=14)
    ap.add_argument("--root", default=str(Path.home() / "SUDARSHAN_CODE" / "sudarshan_repos"))
    a = ap.parse_args()
    rows = []
    for repo in active_repos(Path(a.root), a.days):
        st = git(repo, ["status", "--porcelain=v1", "-b"])
        if not st:
            continue
        lines = st.splitlines()
        dirty = len([l for l in lines[1:] if l.strip()])
        head = lines[0] if lines else ""
        ahead = 0
        import re
        m = re.search(r"ahead (\d+)", head)
        if m:
            ahead = int(m.group(1))
        if dirty or ahead:
            rows.append({"name": repo.name, "dirty": dirty, "ahead": ahead})
    STORE.mkdir(parents=True, exist_ok=True)
    STATUS.write_text(json.dumps({"repos": rows, "at": time.time()}))
    print(f"  {len(rows)} repos with changes written to {STATUS}")


if __name__ == "__main__":
    main()
