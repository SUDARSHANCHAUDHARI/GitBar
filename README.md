<h1 align="center">GitBar</h1>

<p align="center">Scans recently-active repos (modified within N days) for dirty/ahead state and writes status.json, so the…</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

> ⚠️ **v1.0 — written but not yet verified on-device.** Test on your machine before relying on it.

Scans recently-active repos (modified within N days) for dirty/ahead state and writes status.json, so the SwiftBar plugin renders instantly. Stdlib only (git). Run on a schedule or let the plugin trigger it. Usage: python3 gitbar_refresh.py [--days 14] [--root PATH]

## Screenshot

<!-- Add a screenshot at docs/screenshot.png, then uncomment:
<p align="center"><img src="docs/screenshot.png" alt="GitBar screenshot" width="640"></p>
-->
_Screenshot coming soon._

## Installation

Requires [SwiftBar](https://github.com/swiftbar/SwiftBar) (or xbar). Clone the repo, symlink the plugin into your SwiftBar plugins folder, then refresh SwiftBar.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/GitBar.git
# use your SwiftBar plugins folder (set in SwiftBar → Preferences)
ln -sf "$PWD/GitBar/gitbar.5m.py" "$HOME/Library/Application Support/SwiftBar/Plugins/gitbar.5m.py"
```

## Requirements

- SwiftBar or xbar (to run as a menu-bar plugin)

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**GitBar** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
