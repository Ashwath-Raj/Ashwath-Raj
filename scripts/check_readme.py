#!/usr/bin/env python3
from pathlib import Path
import re
import sys

readme = Path("README.md").read_text(encoding="utf-8")
required = [
    "9.69/10", "Qiskit Fall Fest 2026", "DeepMind", "RUSTED AI",
    "GLYVEX", "LUMEN", "RIPTIDE", "Silver-Qx-Finance",
    "LinkedIn", "LeetCode", "400+",
]
missing = [item for item in required if item.lower() not in readme.lower()]
stale = [item for item in ["16+ National Hackathons", "250+ LeetCode"] if item in readme]
links = re.findall(r"\]\((https?://[^)]+)\)", readme)
broken_markdown = len(re.findall(r"<details(?:\s+[^>]*)?>", readme)) != readme.count("</details>")
missing_cards = [name for name in ("about", "languages", "summary") if f"cards/{name}-light.svg" not in readme or f"cards/{name}-dark.svg" not in readme]
if readme.count("<picture>") != 3 or readme.count("</picture>") != 3:
    broken_markdown = True
print(f"README chars: {len(readme)}")
print(f"External markdown links: {len(links)}")
if missing:
    print("Missing expected content:", ", ".join(missing))
if stale:
    print("Potential stale claims:", ", ".join(stale))
if broken_markdown:
    print("Unbalanced <details> tags")
if missing_cards:
    print("Missing light/dark telemetry card references:", ", ".join(missing_cards))
if missing or stale or broken_markdown or missing_cards:
    sys.exit(1)
print("README structural checks passed.")
