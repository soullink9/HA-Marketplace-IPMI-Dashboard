# Contributing to IPMI Dashboard

Thanks for helping. [Development](docs/Development.md) is the map of the code: where things live and how the data
flows. This page has the checks, the rules every change keeps, and how a release is made.

## Checking a change

Every check runs the same way on Gitea, on GitHub and by hand, on Python 3.14 and Node 20 or newer:

```sh
python -m pip install --require-hashes --only-binary=:all: -r requirements-ci.txt   # ruff
python -m pip install -r requirements_test.txt                                      # pytest
ruff check && ruff format --check
pytest
node --test tests/frontend/*.test.mjs
python3 scripts/build_package.py
```

`scripts/install.sh all` and `scripts/check.sh all` run exactly these (they're what the workflows call); use a virtual
environment. The Marketplace's HACS action only runs on GitHub. [tests/README.md](tests/README.md) lists what each
test checks.

## Standards for every change

- **Readable over clever.** Write code a newcomer can follow on the first read.
- **Comment the why**, not what each line does.
- **Plain JavaScript, no framework, no build step, no CDN.** What's in `dist/` is exactly what runs.
- **Keep names consistent**, `camelCase` in JavaScript and `snake_case` in Python, and never rename the strategy or the
  cards: dashboards people already have refer to them.
- **Keep the docs in step.** Comments, the pages under `docs/`, the README and CHANGELOG.md change in the same commit
  as the code they describe.
- **Keep the tests green.** A bug fix adds the situation that caused it to the tests.
- **No new dependencies without approval.** The dashboard has none.
- **Escape everything shown.** Names, events and logs come from servers and apps: put them in HTML only through `esc()`.
- **Ask before anything that turns a server off**, resets it or power cycles it.
- **Nothing from other sites.** No address outside Home Assistant in `dist/` (`tests/test_files.py` checks).

### Test layout

```text
tests/
  README.md               what each file checks
  test_files.py           dist/ and the docs: nothing from other sites, links that lead somewhere
  test_release.py         the release scripts, version agreement, workflows, pinning and no telemetry
  frontend/               node --test files for the dashboard and its helpers (no npm packages)
```

### The Marketplace

`hacs.json` names the dashboard, its module and the oldest Home Assistant it works with: `2026.11.0`. Raise it whenever
the code needs a newer release; the README's and Installation's **Needs:** lines must say the same, and
`tests/test_release.py` fails if they don't. Each release carries `ipmi-dashboard.zip`, which the Marketplace and Gitea
Marketplace unpack; without a release they take the same files from `dist/`. There must never be an integration
(`custom_components/`) in this repository: Gitea Marketplace would then no longer list it as a dashboard card.

### Only the latest Home Assistant

The dashboard targets the current Home Assistant release only. When a release changes something it uses, move to the
new way and raise the minimum, rather than keeping code for older versions.

## Commits

[Conventional Commits](https://www.conventionalcommits.org/): a type, then a short summary in the imperative, lower
case. A release commit ends its subject with `, release <version>`:

```text
feat: a Web UI button per server, release 2026.12.24

One or two sentences on what changed for the user and why:
- first change
- second change
```

Types: `feat`, `fix`, `ci`, `docs`, `refactor`, `test`, `chore`. A breaking change (a renamed card, removed
options) adds `!` (`feat!: ...`) and a `BREAKING CHANGE:` paragraph, and is agreed first. The only trailer used is
`Co-authored-by:` for a human contributor whose work is applied.

## Releasing

Gitea is the main copy of this repository. It push-mirrors to GitHub, the public copy the Marketplace installs from,
so every link in the docs and release notes points at GitHub.

**Versions are dates**: `YYYY.M.D` with no leading zeros (`2026.11.29`, `2026.1.5`), in US Eastern time, and a fourth
number from 2 for another release the same day (`2026.11.29.2`). That's Home Assistant's own format, and it sorts
correctly in the Marketplace (a `-R2` suffix would count as a pre-release). There are no pre-releases. The version
lives in one place, `VERSION` in `dist/ipmi-dashboard.js`.

To cut a release:

1. Make the change, with its docs and tests.
2. Bump `VERSION` in `dist/ipmi-dashboard.js`.
3. Add `## <version>` at the top of [CHANGELOG.md](CHANGELOG.md) (move anything under `## Unreleased` into it):
   user-facing bullets first, developer-only changes under `### Repository`.
4. Run every check above.
5. Commit on `main` (`<type>: <summary>, release <version>`), and tag it: `git tag -a v<version> -m "IPMI Dashboard <version>"`.
6. Push both to Gitea: `git push origin main v<version>`.

A change to documentation only (README, `docs/`, the root `.md` files) isn't a release: commit it as
`docs: <what changed>` with no version bump or tag, and add a bullet under `## Unreleased` → `### Repository` only if
readers should notice it.

What happens next:

- Gitea's **Release** workflow (`.gitea/workflows/release.yml`) checks the tag matches `VERSION` and CHANGELOG.md,
  runs every check, builds `ipmi-dashboard.zip` (repeatable, byte for byte) and publishes the release on Gitea, titled
  `V<version>`, with install steps and that version's changelog section as notes. **Actions → Release → Run
  workflow** with the version does the same for a commit that has no tag yet.
- Gitea's push mirror sends the commits and the tag to GitHub (on each push, and every 8 hours). Every mirror push
  starts GitHub's **Release** workflow, which publishes each version tag GitHub has no release for yet, oldest first,
  with the same files, title and notes. The Marketplace picks it up from there.
- **Never** create tags or releases on GitHub, and never delete or move a tag on Gitea: the mirror makes GitHub's
  tags match Gitea's, so a deleted tag disappears from GitHub too and its release turns into a draft. Fix a bad
  release with a new one.
- **A release that doesn't appear on GitHub:** check the mirror ran (Gitea → Settings → Repository → Mirror settings
  → Synchronize now), then GitHub's Actions tab → Release. Running it by hand (Run workflow) publishes every missing
  release. A failed check there means the release needs a fix in a new version.

**Pinning.** Everything CI uses from outside the repository is pinned: GitHub actions by commit SHA (with the tag in
a comment), Gitea's container image by digest, ruff by version and hashes in `requirements-ci.txt`, and pytest
exactly in `requirements_test.txt`. To update one, look up the new SHA, digest or version, read what
changed (including any telemetry), replace every occurrence (`grep -rn` the old value) and ship it as a release.
There's no Dependabot or Renovate: GitHub is a read-only mirror, so their pull requests could never merge.

**No telemetry, ever**, in the dashboard, CI or tools. Every workflow's `env:` starts with
`GH_TELEMETRY: "false"` and `DO_NOT_TRACK: "1"` (and switches off gh's and pip's update checks), and
`tests/test_release.py` fails if one doesn't. [Privacy](docs/Privacy.md#telemetry) lists every tool checked.

**Workflows.** Gitea's use no actions (they come from GitHub): each job runs in `python:3.14-trixie`, pinned by
digest, and fetches the code with git. Every workflow runs steps with bash, and every shared step is a script in
`scripts/`, so Gitea and GitHub run the same code. Workflows that run on pull requests fetch with plain git rather
than `actions/checkout`. Set an Actions variable `GITEA_INTERNAL_URL` (for example `http://gitea-server:3000`) when
the runner's jobs can't reach Gitea at its public address.

### The Marketplace listing

The HACS action (`.github/workflows/validate.yml`) needs the GitHub repository's description and topics set, and
issues turned on; the push mirror doesn't copy those. Suggested description: "Home Lab dashboard for the IPMI
integration in Home Assistant: servers, sensors, power controls and TrueNAS apps." Topics: `home-assistant`, `hacs`,
`lovelace`, `dashboard`, `ipmi`, `homelab`.

## Reporting bugs

[Open an issue](https://github.com/soullink9/HA-Marketplace-IPMI-Dashboard/issues/new/choose) with the versions of Home
Assistant, IPMI and IPMI Dashboard, your browser or app, what you did and what you expected, and a screenshot if it's
about how something looks. Security problems go through [SECURITY.md](SECURITY.md) instead.

Please follow the [Code of Conduct](CODE_OF_CONDUCT.md).
