# Development

This page explains how the code fits together. How to check a change and how to release are in
[CONTRIBUTING.md](../CONTRIBUTING.md).

## File structure

```text
README.md                 the front page; CHANGELOG.md, CONTRIBUTING.md, SECURITY.md, CODE_OF_CONDUCT.md beside it
hacs.json                 the Marketplace's file: name, the module's file name, and the minimum Home Assistant
dist/                     the dashboard: exactly what gets installed, with no build step
├── ipmi-dashboard.js     the cards, the dashboard strategy that lays them out, and VERSION (the only version number)
├── ipmi-helpers.js       pure helpers: formatting, and working out a status
└── server.svg            the drawing for a server without a picture
brand/                    the icon (256 and 512 px), exported from docs/images/icon.svg; not part of what gets installed
docs/                     every other page; docs/images/ has the logo, screenshots and icon.svg (the icon's source)
scripts/                  install.sh and check.sh (what CI runs), and the release helpers
tests/                    pytest for the files and release scripts; tests/frontend/ for the dashboard (node --test)
.gitea/workflows/         tests and releases on Gitea, the main copy (no GitHub needed)
.github/workflows/        GitHub's checks (CI, and the Marketplace's Validate) and its copy of each release
```

## How it works

- `ipmi-dashboard.js` is a dashboard resource (a JavaScript module). Home Assistant loads resources with any dashboard,
  and when **Add dashboard** opens, which lists every entry of `window.customStrategies`.
- It defines the strategy `custom:ipmi-homelab` and three cards. The strategy asks IPMI what exists each time the
  dashboard opens and returns the tabs: Overview, one per server, and Applications when TrueNAS Apps is set up.
- Each card redraws only when something it shows changes, and in place (`morphChildren`), so graphs, icons, menus and
  scroll positions stay put. The graphs are Home Assistant's own cards.
- It finds its helpers and drawing next to itself (`import.meta.url`), because every marketplace installs to a folder
  of its own. The helpers are loaded with the module's own `?v=…`, so an update fetches both afresh.

**Names that must not change**, because dashboards people already have refer to them: `custom:ipmi-homelab`,
`custom:ipmi-overview-card`, `custom:ipmi-server-card` and `custom:ipmi-apps-card`.

## The IPMI integration

The data comes from two websocket commands of the [IPMI](https://github.com/soullink9/HA-Marketplace-IPMI) integration
(`custom_components/ipmi/dashboard.py`), both for administrators only:

| Command | What it does |
|---|---|
| `ipmi/dashboard` | The model: `servers` (details, and entity IDs sorted by what they are) and `truenas` (apps, categories, pools, system entities). Values come from the entities' states |
| `ipmi/dashboard/truenas_url` | Saves where the TrueNAS button goes (`entry_id`, `url`) |

The two projects are released separately, so either can be the newer one: treat anything added to the model later as
optional. Without IPMI (or with one from before the dashboard existed), Home Assistant answers `unknown_command`, and
`modelProblem()` turns that into a message that says what to do.

## Testing

```bash
scripts/install.sh all                  # ruff, pytest, and Node if missing
scripts/check.sh all                    # ruff, pytest, node --test, and building ipmi-dashboard.zip
```

`tests/frontend/` runs under Node with no browser and no packages, so keep logic in `ipmi-helpers.js` where a test can
reach it. What the cards look like is checked by hand: open the dashboard in Home Assistant, light and dark, and at a
phone's width. [tests/README.md](../tests/README.md) lists what each file checks.

## Tests and releases: the files

| File | What it does |
|---|---|
| `scripts/install.sh` | Installs ruff (hashed) and, for the tests, requirements_test.txt and Node |
| `scripts/check.sh` | ruff, pytest, the dashboard's tests and building the zip: every check, the same on Gitea, GitHub and by hand |
| `scripts/build_package.py` | Builds `build/ipmi-dashboard.zip` byte for byte the same every time, then checks it |
| `scripts/check_package.py` | Checks the zip holds exactly `dist/`'s files, at the top, as the marketplaces unpack it |
| `scripts/release_notes.py` | Checks the tag against `VERSION` and CHANGELOG.md, and writes the release notes |
| `scripts/publish_gitea_release.py` | Publishes the release on Gitea through its API |
| `scripts/plan_github_releases.py` | Lists the version tags GitHub has no release for yet |
| `.gitea/workflows/test.yml`, `release.yml` | Gitea: every check on each push; the release on a version tag |
| `.github/workflows/ci.yml`, `validate.yml`, `release.yml` | GitHub: ruff and the tests; the HACS action; the same releases as Gitea |
