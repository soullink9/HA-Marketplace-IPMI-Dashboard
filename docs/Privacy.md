# Privacy

The dashboard runs in your browser and only talks to your own Home Assistant. It contacts nothing on the internet
itself, and has no analytics, tracking or telemetry of any kind.

| Sent to | What is sent | Why | How often |
|---|---|---|---|
| Your Home Assistant | A request for IPMI's dashboard data, history, statistics and activity, over the connection Home Assistant's own pages use | To show your servers | While the dashboard is open: when it opens and about every 30 seconds; history every 10 minutes |
| Your Home Assistant | The button or switch you pressed, or the TrueNAS web address you entered | Because you pressed it | Only when used |

Its files are served by your Home Assistant. They load nothing from other sites (no fonts, scripts, images or
libraries), and a test checks they hold no address on another site. A server's picture must be a path your Home
Assistant serves (`/local/...`).

The one thing the dashboard shows that it doesn't choose itself is each app's icon on the Applications tab: that is
the picture TrueNAS Apps gives its update entities, which comes from the app's catalog entry in TrueNAS. For catalog
apps that is usually an address on TrueNAS's own site, so your browser fetches the icon from there, just as it does
wherever Home Assistant shows that update entity. An app with no icon gets a plain app symbol instead.

The dashboard remembers your Cards/List choices in your browser's local storage; they never leave the browser.

The pages here load nothing from other sites, except the README's two My Home Assistant buttons, which are images on
my.home-assistant.io (Home Assistant's own site). Viewing the README on GitHub or in the Marketplace loads them.

## Telemetry

None, anywhere in the project: not in the dashboard, the tests or CI. Tools whose
telemetry or update checks are on by default are switched off in every workflow, and `tests/test_release.py` fails
if a workflow leaves one out:

| Tool | Status |
|---|---|
| GitHub CLI (`gh`), used by GitHub's release workflow | Telemetry on by default; off with `GH_TELEMETRY=false` and `DO_NOT_TRACK=1`. Its update checks are off too (`GH_NO_UPDATE_NOTIFIER=1`, `GH_NO_EXTENSION_UPDATE_NOTIFIER=1`) |
| pip | Its check for a newer pip is off (`PIP_DISABLE_PIP_VERSION_CHECK=1`). Installing from PyPI sends PyPI a User-Agent (operating system, Python version) that feeds its public download statistics: that is PyPI's server log, not code in this project, and can't be switched off |
| `actions/checkout` on pull requests to a public repository | Sends GitHub a report with no way to turn it off, so the workflows that run on pull requests fetch the code with plain `git` instead |
| The HACS action, `actions/setup-python`, ruff | Checked: no telemetry |
| pytest | Checked: no telemetry; the tests run offline |
| Node's test runner (`node --test`) | Checked: no telemetry; no npm packages are used |

## Security

- **No credentials.** The dashboard has none and asks for none. The BMC logins stay in the IPMI integration.
- **Administrators only.** IPMI gives the dashboard's data to administrators only, whoever opens the page.
- **Commands** are Home Assistant's own button, switch and TrueNAS Apps actions, with the permissions of the signed-in
  user. Anything that turns a server off, resets it or power cycles it asks first.
- **Text from servers and apps** (names, events, logs) is always shown as text, never run as HTML.
- **Reporting a vulnerability:** see [SECURITY.md](../SECURITY.md).
