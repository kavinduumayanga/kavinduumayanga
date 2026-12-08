# Maintaining the profile

[Desktop preview, dark](preview/desktop-dark.webp) · [Desktop preview, light](preview/desktop-light.webp) · [Phone preview, dark](preview/mobile-dark.webp)

The screenshots show GitHub-rendered Markdown in a profile README container with this branch's assets. Names, roles, projects and credentials are editable in the root README. The shell animation is in `assets/terminal/boot.svg`. It finishes after a few seconds and supports reduced motion.

## Claims and sources

- The [published profile used for this redesign](https://github.com/kavinduumayanga/kavinduumayanga/blob/bf2ae26df3c715df2a41ce60041d98e20b4ad232/README.md) reports 15+ technical sessions, 1,000+ attendees and four certifications. These are owner-reported totals.
- The linked Microsoft Learn records matched the four badge names and showed active credentials on 9 December 2026. The existing badge artwork is under `assets/certifications/`.
- The project selection comes from a December 2026 review of 24 public repositories, including five forks. The [multi-tier lab](https://github.com/kavinduumayanga/devops-multi-tier-deployment) documents manual provisioning and tested failover. The [DevLaunch workshop](https://github.com/kavinduumayanga/github-actions-devdays-demo) includes tests and deployment instructions. The [Static Web Apps project](https://github.com/kavinduumayanga/azure-staticweb-demo/tree/main/.github/workflows) includes a deployment workflow. [TutorSphere PR #80](https://github.com/kavinduumayanga/tutorsphere-platform/pull/80) records the Blob Storage migration work.
- Toolbox marks are stored locally. The additional SVGs come from [Devicon v2.17.0](https://github.com/devicons/devicon/tree/v2.17.0/icons). The distribution license is in [assets/icons/LICENSE](../assets/icons/LICENSE).

## Activity artwork

The bar chart records a fixed six-month period. Its figures come from the daily counts on [GitHub's public calendar](https://github.com/users/kavinduumayanga/contributions?from=2026-06-01&to=2026-11-30). June through November 2026 totalled 22, 14, 5, 42, 54 and 12 contributions respectively. If the period changes, update the chart, filename, README total, dates and alt text together.

The workflow refreshes a separate animated calendar on the `output` branch. It uses the automatic GitHub token and grants write access only to the publish job. The GIF under `assets/animations/` is an archived copy. Neither the profile nor its screenshots depend on a successful scheduled run.
