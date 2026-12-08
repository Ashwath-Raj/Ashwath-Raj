# Profile README deployment notes

This package is designed for `Ashwath-Raj/Ashwath-Raj`.

## What is included

- `README.md` — the redesigned profile README.
- `cool-readme.yml` — configuration for Pedro Catalao's animated cards.
- `.github/workflows/profile-telemetry.yml` — scheduled generation and publication to a dedicated `cards` branch.
- `docs/PROFILE_README_NOTES.md` — design, verification and update notes.
- `scripts/check_readme.py` — basic link / stale-claim / section checks.
- `profile/README-preview.html` — browser preview of the layout (GitHub Markdown approximated).
- `scripts/deploy_to_github.sh` — authenticated local deploy helper that commits the package to `main` without uploading source CSVs.

## Deploy the README package

From the extracted package directory, run:

```bash
bash scripts/deploy_to_github.sh
```

The script validates the README, clones `Ashwath-Raj/Ashwath-Raj`, copies only the README, card configuration, workflow and documentation files, creates a commit, and pushes to `main`. It does not upload the source CSVs. Authenticate Git first (`gh auth login` is recommended), and inspect the printed commit URL.

## Enable the animated SVG cards

The `github-cool-readme` project currently requires a **classic personal access token** with `repo`, `read:org`, and `read:user` scopes for its private/organization-aware statistics.

1. In GitHub, create a classic PAT with those scopes. Do not paste it into a file or chat.
2. In `Ashwath-Raj/Ashwath-Raj`, open **Settings → Secrets and variables → Actions → New repository secret**.
3. Name it `CARDS_TOKEN` and paste the token value.
4. Confirm the repository Actions workflow token has `Contents: Read and write` permission. The workflow file explicitly requests this permission.
5. Open **Actions → Refresh profile telemetry → Run workflow**.
6. After the first successful run, the `cards` branch should contain six theme-aware SVG files: `about-light.svg`, `about-dark.svg`, `languages-light.svg`, `languages-dark.svg`, `summary-light.svg`, and `summary-dark.svg`. The README displays all three cards and selects the light/dark version automatically.
7. Open the workflow run and confirm the **Generate animated SVG cards** and **Publish cards to the dedicated cards branch** steps both pass. Then open the `cards` branch and confirm it contains all eight SVG assets.

If you prefer not to grant the broader `repo` scope, you can omit the card workflow and use only the static README. Do not replace this with an untrusted third-party stats proxy.

## Notes

- `CARDS_TOKEN` is only used by the action to collect the statistics described by its upstream project. It is not stored in the repository.
- `GITHUB_TOKEN` publishes generated SVG assets to the separate `cards` branch.
- The workflow schedule is daily; GitHub may delay or skip scheduled runs. `workflow_dispatch` allows manual refreshes.
- Dynamic images are cached by GitHub. A newly generated card can take time to appear.
- The static README remains complete if the telemetry workflow is disabled.
