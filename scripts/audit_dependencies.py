#!/usr/bin/env python3
"""Fail CI on pub advisories for resolved dependencies, including dev tooling."""

import json
from pathlib import Path
import subprocess
import sys

affected = []
for directory in sys.argv[1:] or ["."]:
    if not (Path(directory) / "pubspec.lock").is_file():
        sys.exit(f"{directory}: missing pubspec.lock; run flutter pub get first")
    result = subprocess.run(
        ["flutter", "pub", "outdated", "--json", "--show-all"],
        cwd=directory,
        capture_output=True,
        text=True,
        timeout=180,
    )
    if result.returncode:
        sys.exit(result.stderr or result.stdout or "pub audit request failed")
    packages = json.loads(result.stdout)["packages"]
    if not isinstance(packages, list):
        sys.exit(f"{directory}: unexpected pub report format")
    for package in packages:
        flag = package.get("isCurrentAffectedByAdvisory")
        if not isinstance(flag, bool):
            sys.exit(f"{directory}: pub report lacks a boolean advisory flag")
        if flag:
            affected.append(f"{directory}: {package['package']} {package['current']['version']}")
    print(f"{directory}: checked {len(packages)} packages", flush=True)

if affected:
    sys.exit("Security advisories affect:\n" + "\n".join(affected)
             + "\nRun flutter pub get for advisory links.")
print("No known pub security advisories found.")
