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

# refresh in the background so the menu stays instant
subprocess.Popen([PY, HELPER], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

try:
    data = json.loads(STATUS.read_text())
    repos = data.get("repos", [])
except Exception:
    repos = []

dirty = sum(1 for r in repos if r["dirty"])
print(f"🌿{(' ' + str(len(repos))) if repos else ''}")
print("---")
if not repos:
    print("All active repos clean (or first run)")
for r in sorted(repos, key=lambda x: -(x["dirty"] + x["ahead"])):
    bits = []
    if r["dirty"]:
        bits.append(f"{r['dirty']} dirty")
    if r["ahead"]:
        bits.append(f"{r['ahead']} ahead")
    print(f"{r['name']}  ({', '.join(bits)})")
print("---")
print("About GitBar")
print("-- Version: 1.0")
print("-- Author: Sudarshan Chaudhari")
print("-- Company: SudarshanTechLabs")
print("-- © 2026 SudarshanTechLabs. All rights reserved.")
print("-- sunny.sudarshan@gmail.com | href=mailto:sunny.sudarshan@gmail.com")
print("Refresh | refresh=true")
