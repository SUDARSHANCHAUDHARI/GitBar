#!/usr/bin/env python3
# <xbar.title>GitBar</xbar.title>
# <xbar.version>1.0</xbar.version>
# <xbar.author>Sudarshan</xbar.author>
# <xbar.desc>Menu-bar count of active repos with uncommitted / unpushed changes.</xbar.desc>
# <xbar.dependencies>python3</xbar.dependencies>
"""GitBar — SwiftBar/xbar plugin. Reads status.json (kicks the refresher for next time)."""
import os
import sys
import json
import subprocess
from pathlib import Path

HELPER = os.path.join(os.path.dirname(os.path.realpath(__file__)), "gitbar_refresh.py")
PY = sys.executable or "/usr/bin/python3"
STATUS = Path.home() / "Library" / "Application Support" / "GitBar" / "status.json"
ROOT_CONF = STATUS.with_name("root.txt")

# refresh in the background so the menu stays instant
subprocess.Popen([PY, HELPER], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def menu_text(s):
    """Repo folder names are untrusted: a "|" would start SwiftBar params (bash=, href=),
    a newline would add menu lines, and a leading "-" would make a separator or submenu."""
    s = "".join(ch if ch.isprintable() else " " for ch in str(s))
    return s.replace("|", "¦").lstrip("-") or "?"


def count(v):
    return v if isinstance(v, int) and v > 0 else 0


try:
    data = json.loads(STATUS.read_text())
    repos = [
        {"name": r.get("name", ""), "dirty": count(r.get("dirty")), "ahead": count(r.get("ahead"))}
        for r in data.get("repos", [])
        if isinstance(r, dict)
    ]
except Exception:
    repos = []

print(f"🌿{(' ' + str(len(repos))) if repos else ''}")
print("---")
if not repos and not ROOT_CONF.exists():
    print(f"Write your repos folder in: {ROOT_CONF}")
elif not repos:
    print("All active repos clean (or first run)")
for r in sorted(repos, key=lambda x: -(x["dirty"] + x["ahead"])):
    bits = []
    if r["dirty"]:
        bits.append(f"{r['dirty']} dirty")
    if r["ahead"]:
        bits.append(f"{r['ahead']} ahead")
    print(f"{menu_text(r['name'])}  ({', '.join(bits)})")
print("---")
print("About GitBar")
print("-- Version: 1.0")
print("-- Author: Sudarshan Chaudhari")
print("-- Company: SudarshanTechLabs")
print("-- © 2026 SudarshanTechLabs. MIT License.")
print("-- sunny.sudarshan@gmail.com | href=mailto:sunny.sudarshan@gmail.com")
print("Refresh | refresh=true")
