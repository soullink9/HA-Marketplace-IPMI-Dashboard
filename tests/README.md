# Tests

pytest for the repository's files and release scripts, and Node's own test runner for the dashboard. Nothing touches the
network. From the repository root, in a Python 3.14 environment:

```sh
scripts/install.sh all     # requirements-ci.txt (ruff), requirements_test.txt (pytest), and Node if missing
scripts/check.sh all       # ruff, pytest, node --test tests/frontend/*.test.mjs, building ipmi-dashboard.zip
```

| File | What it checks |
|---|---|
| `test_files.py` | `dist/` holds exactly the dashboard's files, loads nothing from other sites and works from any folder; redraws happen in place and grids fit a phone; the icon is the right size; every docs page is linked and every link leads somewhere |
| `test_release.py` | The release scripts (against a fake Gitea), the date version and tag pattern, the minimum Home Assistant everywhere, the workflows' rules, pinning, and no telemetry |
| `frontend/ipmi-dashboard.test.mjs` | The names it registers under, loading it twice, the tabs it lays out, and the message without IPMI |
| `frontend/ipmi-helpers.test.mjs` | The formatting and status helpers |

None of these show what it looks like: open the dashboard in Home Assistant too.
