# Maintaining the CloudOps profile

[Dark desktop preview](previews/profile-1280-dark.png) · [Light desktop preview](previews/profile-1280-light.png) · [Mobile preview](previews/profile-390-dark.png)

## Edit the profile

Edit the introduction, timeline and footer directly in [the README](../README.md). Keep the public contact links there. No email address is published.

[The profile configuration](../config/profile.json) supplies the toolbox, credential records, project cards and community metrics. Update the three `impact` entries when the owner revises the figures. GitHub activity never changes them. Toolbox groups have a `status` field so technologies can move from learning to hands-on when there is project evidence. Each tool pairs a local icon filename with a readable name.

Project entries include the repository slug, title, display lines, icons, engineering highlight and description. A new credential needs its individual Microsoft Learn credential ID and the issuer's corresponding badge at `assets/certifications/<code>-badge.svg`. Preserve the original artwork. The generator produces a separate card with the same code.

From the repository root, run:

```sh
python3 scripts/generate-assets.py
python3 scripts/validate-assets.py
git diff --check
```

The generator uses Python's standard library, reads the committed activity snapshot, and replaces only the marked blocks in the README. Commit the regenerated assets with configuration changes. The original illustrations remain available under `assets/`.

## Sources and scope

- The [seven-VM lab](https://github.com/kavinduumayanga/devops-multi-tier-deployment) documents manual service setup, load balancing, monitoring and failover testing. Its Vagrantfile identifies Ubuntu and CentOS Stream guests.
- The [health monitor](https://github.com/kavinduumayanga/linux-server-health-monitor) documents the resource checks, service restart attempts and cron schedule. The [Azure demo](https://github.com/kavinduumayanga/azure-staticweb-demo) includes its deployment workflow. [CertLoop](https://github.com/kavinduumayanga/certloop) documents batch generation, operator approval and delivery tracking. The [RideLink backend](https://github.com/kavinduumayanga/ridelink-backend) also supports the Spring Boot entry.
- AWS and Docker are listed under learning. The featured repositories do not establish a completed deployment using either technology.
- The community roles, dates and impact figures come from the owner. The [Dev Days demo](https://github.com/kavinduumayanga/github-actions-devdays-demo) and [Colombo event site](https://github.com/kavinduumayanga/global-az-bootcamp-colombo-website-react) provide public examples. The [Vagrant issue](https://github.com/hashicorp/vagrant-vmware-desktop/issues/185) is a user-submitted bug report.
- All four credential links open individual Microsoft Learn records. Their titles, active status and common profile owner were checked against the issuer's public API on December 9, 2026 in Sri Lanka. Original contact documents and certificates are excluded from this repository.

## Artwork

The terminal, network illustration, delivery loop, cards and graphs are generated here. The main illustrations have dark and light desktop versions and a shorter-width layout for mobile. The mobile SVG and self-contained cards adapt their palette inside the image. The banner keeps the name and roles visible throughout the boot sequence. The lifecycle trace completes in 4.5 seconds. Both diagrams remain readable without motion.

Most technology marks come from [Devicon at the pinned revision](https://github.com/devicons/devicon/tree/6a37858047b0e8d9c9c0e68f4a071fc410652e89), with its [MIT license](../assets/icons/LICENSE). The VMware mark comes from [Simple Icons](https://github.com/simple-icons/simple-icons/blob/0f54c2ddbf50ec971b8ae81da3188617a0aead10/icons/vmware.svg), with its [CC0 dedication](../assets/icons/LICENSE-simple-icons.md). NFS uses an original shared-folder symbol. Trademark rights remain with the owners.

Official badge artwork comes from Microsoft Learn's [associate](https://learn.microsoft.com/en-us/media/learn/certification/badges/microsoft-certified-associate-badge.svg), [fundamentals](https://learn.microsoft.com/en-us/media/learn/certification/badges/microsoft-certified-fundamentals-badge.svg), [GitHub Actions](https://learn.microsoft.com/en-us/media/learn/certification/badges/github-actions.svg) and [GitHub Foundations](https://learn.microsoft.com/en-us/media/learn/certification/badges/github-foundations.svg) assets. They identify the corresponding earned credentials.

## Daily GitHub activity

The [existing snake workflow](../.github/workflows/snake.yml) runs daily at **08:07 Sri Lanka time** (02:37 UTC), on a push to main and on manual dispatch. Pull requests run read-only validation. Only the publishing job has write permission. It publishes to the existing `output` branch. No job pushes to main, and no personal access token, hosting service or new secret is required.

The daily report uses GitHub's public repository and language APIs and the signed-out contribution calendar. It counts owned, public, non-fork repositories and their received stars. Language shares weight code bytes across these repositories. The streak counts consecutive active dates in the trailing 365-day UTC window and allows today to remain open. The twelve bars cover consecutive seven-day periods ending on the snapshot date. The calendar can include anonymous contributions the owner has made visible on their profile.

The pinned snake action supplies the animation. The workflow combines it with the dashboard at the two existing snake URLs. A text report and machine-readable data accompany the images on `output`. A failed fetch or incomplete calendar stops publication, leaving the previous report intact. The README also includes a dated local snapshot with a text equivalent. It changes only when deliberately refreshed:

```sh
python3 scripts/fetch-activity.py assets/stats/snapshot.json
python3 scripts/generate-assets.py
python3 scripts/validate-assets.py
```

## Rendering and release checks

`python3 scripts/check-render.py` uses an authenticated GitHub CLI to send the README to GitHub's Markdown API. It checks the sanitized image markup, local references, public links and credential ownership. LinkedIn returns HTTP 999 to automated requests. The link matches the owner's supplied profile URL.

For visual review, `scripts/preview-profile.py` takes the sanitized markup into the signed-out GitHub profile layout and substitutes working-tree images and a locally composed report. Its optional dependencies are Playwright, Chromium and ImageMagick. They are not needed to maintain the artwork or run the daily workflow. With those installed, run `python3 scripts/preview-profile.py`, or pass `--channel chrome` to use an installed Chrome browser.

Prepublication checks covered 320, 390, 768, 1024 and 1280 px viewports, both desktop themes, image decoding, mobile text overflow, SVG geometry, reduced motion, static labels, streak edge cases and workflow syntax with actionlint. Preview images show the daily composite as it will look after the first successful run.

To release, review the feature branch and merge it through the normal pull request process. The merge triggers the upgraded workflow. Until its first successful publish, the existing output URLs continue to serve the previous snake. Check the first run and the live profile to confirm delivery through GitHub's image cache.
