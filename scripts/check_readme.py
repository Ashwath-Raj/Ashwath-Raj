#!/usr/bin/env python3
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
readme = (root / "README.md").read_text(encoding="utf-8")
required = [
    "9.69/10", "Qiskit Fall Fest 2026", "DeepMind", "RUSTED AI",
    "Silver-Qx-Finance", "GLYVEX", "400+", "LinkedIn", "LeetCode",
    "cards/green/about-light.svg", "cards/green/about-dark.svg",
    "cards/classic/languages-light.svg", "cards/classic/languages-dark.svg",
    "cards/classic/summary-light.svg", "cards/classic/summary-dark.svg",
]
missing = [item for item in required if item.lower() not in readme.lower()]
stale = [item for item in ["16+ National Hackathons", "250+ LeetCode", "capsule-render.vercel.app"] if item in readme]
details_open = len(re.findall(r"<details(?:\s+[^>]*)?>", readme))
details_close = readme.count("</details>")
pictures_open = readme.count("<picture>")
pictures_close = readme.count("</picture>")
errors = []
if details_open != details_close:
    errors.append(f"Unbalanced details tags ({details_open} open, {details_close} close)")
if pictures_open != pictures_close:
    errors.append(f"Unbalanced picture tags ({pictures_open} open, {pictures_close} close)")
for cfg in ("cool-readme-green.yml", "cool-readme-classic.yml"):
    if not (root / cfg).is_file():
        errors.append(f"Missing generator config: {cfg}")
workflow = (root / ".github/workflows/profile-telemetry.yml").read_text(encoding="utf-8")
for token in ("pedrocatalao/github-cool-readme@v1", "cool-readme-green.yml", "cool-readme-classic.yml", "CARDS_TOKEN", "git push --force origin cards"):
    if token not in workflow:
        errors.append(f"Workflow missing expected setting: {token}")
print(f"README size: {len(readme)} characters / {len(readme.splitlines())} lines")
print(f"Details tags: {details_open}; picture tags: {pictures_open}")
if missing:
    errors.append("Missing expected content: " + ", ".join(missing))
if stale:
    errors.append("Stale/removed markup still present: " + ", ".join(stale))
if errors:
    for e in errors:
        print("ERROR:", e)
    sys.exit(1)
print("README and dual-generator workflow checks passed.")
