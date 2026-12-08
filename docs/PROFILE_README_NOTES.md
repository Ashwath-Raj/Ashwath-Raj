# Profile README design notes

## Art direction

A technical field notebook / instrument panel: deep navy, desaturated cyan, restrained orange accents, compact metadata, and expandable project case files. The README avoids the usual wall of colorful skill badges.

## Content hierarchy

1. Field notes: concise positioning statement and professional links.
2. Signals: academic, coding, competition and platform-feedback proof points.
3. Selected builds: eight primary case files, each with engineering surface and maturity notes.
4. Experience and research.
5. Curated technical toolbox.
6. Live GitHub telemetry.
7. Leadership and contact routes.

## Evidence decisions

- Uses the latest confirmed CGPA of 9.69/10.
- Uses 40+ hackathons and 400+ LeetCode problems from current supplied portfolio context.
- Qiskit Fall Fest 2026 Optimization Track is a team first-place result; QTalks is an individual first-place result.
- DeepMind × Google Cloud Startup Buildathon is Final 15 of around 200 shortlisted teams; no Top 7 claim.
- LeetCode credited 100 LeetCoins and confirmed the Problem 297 feedback informed test-suite improvements. No claim that the user authored LeetCode's code change.
- GOPIKA's 93.4% figure is scoped to context-selection correctness, not model accuracy.
- LUMEN and LARA are labelled prototypes/competition implementations, not production deployments.
- Team contributions are not inflated into solo ownership.

## Privacy and contact

The CSV files are source material only. They are not copied into this package or published to the repository. The archive did not contain a verified telephone number. Email contact was therefore not guessed or included; LinkedIn is the preferred contact route.

## Updating the profile

Update claims only when source evidence supports the new value. Keep the distinction between:
- personal awards and team awards;
- research results and prototype results;
- implemented features and roadmap proposals;
- model accuracy and subsystem-specific validation.

## Telemetry implementation

- Uses the upstream `pedrocatalao/github-cool-readme@v1` composite action and its documented settings schema.
- Generates three cards (`about`, `languages`, `summary`) in light and dark variants.
- Deliberately leaves out repository-star rankings, external pull-request, streak and weekly-rhythm cards so weak popularity/activity signals do not dominate the profile.
- Publishes generated SVGs to the dedicated `cards` branch, not `main`.
- Requires repository secret `CARDS_TOKEN` (classic PAT with `repo`, `read:org`, and `read:user`, as specified by upstream). The GitHub Actions workflow token only publishes the generated files.
- Acceptance check: the workflow run passes and `cards` contains all six SVGs. Before first successful run, README image URLs return 404 by design.
