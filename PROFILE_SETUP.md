# GitHub profile README · v4

Target: `Ashwath-Raj/Ashwath-Raj`

## Design

- Compact profile README (quick positioning, quantified highlights, five featured builds, experience/research).
- ASCII masthead only; no capsule-render banner or oversized gradient art.
- Two styles generated from the upstream `pedrocatalao/github-cool-readme` action:
  - `green/about-*`: transparent green dot-matrix About card.
  - `classic/languages-*` and `classic/summary-*`: theme-aware classic stats and language cards.
- Download rankings and notable external-PR cards are omitted because there is no verified evidence that those signals are strong enough to feature.
- Raw source CSVs are not included.

## Deploy

Extract the ZIP, enter the extracted folder and run:

```bash
bash scripts/deploy_to_github.sh
```

The deploy script validates the README, clones the profile repo, replaces the README and the telemetry workflow/config files, then commits and pushes to `main`. It removes the old `cool-readme.yml` config to avoid ambiguity. It does not push raw CSVs or credentials.

## Enable animated cards

The generator is the upstream `pedrocatalao/github-cool-readme@v1` GitHub Action. This package does not reimplement its SVG renderer.

1. Create a **classic GitHub personal access token** with the upstream-required `repo`, `read:org`, and `read:user` scopes.
2. In `Ashwath-Raj/Ashwath-Raj`, add it under **Settings → Secrets and variables → Actions** as `CARDS_TOKEN`. Never put the token in this folder or README.
3. Confirm Actions is enabled and the workflow's `GITHUB_TOKEN` has `Contents: Read and write` (the workflow requests `contents: write`).
4. Go to **Actions → Refresh profile telemetry → Run workflow**.
5. A successful run creates/updates the `cards` branch with six SVG files:
   - `green/about-light.svg`
   - `green/about-dark.svg`
   - `classic/languages-light.svg`
   - `classic/languages-dark.svg`
   - `classic/summary-light.svg`
   - `classic/summary-dark.svg`

Both light and dark variants are selected by `<picture>` in the README. The schedule refreshes daily; GitHub can delay scheduled workflow starts. Manual workflow dispatch remains available.

## Validation

Run:

```bash
python3 scripts/check_readme.py
```

The validation checks required content, balanced markup and all six card links. The SVG outputs themselves can only be verified after the first authenticated Actions run.
