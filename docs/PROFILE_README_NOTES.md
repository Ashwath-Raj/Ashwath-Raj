# Profile README design notes · v4

## Visual direction

A compact, text-first engineering identity. The masthead is a short ASCII terminal label, not a generated banner. Green dot-matrix and classic GitHub cards provide the only high-contrast visual elements.

## Content hierarchy

1. Name and discipline, with direct contact links.
2. Four high-signal facts and three key recognitions.
3. Five selected builds with concise scopes.
4. Two internships and research.
5. Curated technical focus.
6. Green About and classic languages/activity cards.

The detailed 445-entry skill inventory, long project descriptions and broader leadership chronology remain on the portfolio rather than bloating the profile README.

## Card design

The workflow invokes the upstream `pedrocatalao/github-cool-readme@v1` composite action twice with two supported config files. The green config renders only the About card using the dot-matrix style. The classic config renders languages and summary. Outputs are published into `green/` and `classic/` folders on the dedicated `cards` branch.

Downloads are intentionally not enabled: that upstream card measures public release-asset downloads and public usage of GitHub Actions, not generic project views. No strong verified signal was available to justify showing it. Notable contributions, weekly rhythm and streak cards are also excluded.

## Accuracy

- CGPA: 9.69/10.
- Hackathons: 40+.
- LeetCode: 400+ problems solved.
- Qiskit Fall Fest 2026 Optimization Track: 1st Place, team result; user was Team Lead.
- QTalks 2026: 1st Place, individual.
- DeepMind × Google Cloud Startup Buildathon India 2026: Final 15 of approximately 200 teams.
- LeetCode Problem 297: feedback informed test-suite improvements; LeetCoins credit received. No claim of directly authoring LeetCode's internal code.
- GOPIKA 93.4% metric refers to context-selection correctness, not model accuracy.
- LARA and other prototype work is not described as a production deployment.
