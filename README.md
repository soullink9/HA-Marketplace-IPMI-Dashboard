# Disclosure

This project was primarily created for personal use and for my family. While I may provide updates, they are not guaranteed. However, if you've stumbled upon this and find it interesting, feel free to download and use it. I had a great time building this and hope you enjoy it.

Note: Built with the assistance of Claude.ai. I'm putting it here now so you don't have to hunt for it below.

<p align="center">
  <img src="docs/images/logo.png" alt="soullink9 logo" width="200">
</p>

# IPMI Dashboard

The Home Lab dashboard for Home Assistant: every server at a glance, a tab per server, and your TrueNAS apps. It's the
optional companion of the [IPMI](https://github.com/soullink9/HA-Marketplace-IPMI) integration, which reads and
controls your servers through their BMC, for anyone who wants a ready-made dashboard rather than building one.

[![Open your Home Assistant instance and open this repository in the Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=soullink9&repository=HA-Marketplace-IPMI-Dashboard&category=plugin)

[![Open your Home Assistant instance and show your dashboards.](https://my.home-assistant.io/badges/lovelace_dashboards.svg)](https://my.home-assistant.io/redirect/lovelace_dashboards/)

- **Overview**: how many servers are on, average temperature, total power draw and fan speed, a card or table row per
  server with its power menu, power and temperature history, and the newest event log entries.
- **A tab per server**: its state, sensors with their limits, 24-hour graphs, hardware details, event log and controls.
  Every button that turns a server off, resets it or power cycles it asks first.
- **Applications**: your TrueNAS apps by category with their CPU, memory and network use, start and stop, logs and
  updates, when [TrueNAS Apps](https://github.com/soullink9/HA-Marketplace-TrueNAS-Apps) is set up.
- **Lays itself out**: add a server and it gets its tab, with nothing to edit.
- **Fits your theme and your phone**, light or dark, and loads nothing from the internet itself.
- Setup is done entirely in the UI, with no YAML, API keys or extra packages, and updates need no restart.

It appears as a dashboard in your sidebar. This is a hobby project, and the dashboard has your servers' power buttons:
it only works for administrators.

![The Home Lab dashboard](docs/images/dashboard-overview.png)

## Install

**Needs:** Home Assistant 2026.11 or newer. It also needs the
[IPMI](https://github.com/soullink9/HA-Marketplace-IPMI) integration with at least one server added.

1. **Download.** In the Marketplace (**Settings → Marketplace**), add this repository as type **Dashboard** and install
   **IPMI Dashboard**; or install it from the **Dashboard cards** tab of
   [Gitea Marketplace](https://github.com/soullink9/HA-Marketplace-Gitea_Marketplace).
2. **Add the dashboard.** Go to **Settings → Dashboards → Add dashboard**, choose **Home Lab (IPMI)** under Community
   dashboards, give it a title and icon, and turn on **Admin-only**. If you already have the Home Lab dashboard from
   an earlier IPMI release, skip this: it carries on as it is.
3. **Configure.** What it shows for each server is set on the IPMI integration, under **Configure → Home Lab dashboard**. The
   [Dashboard](docs/Dashboard.md#what-ipmi-cant-read-the-dashboard-settings) page explains what you can set.

## Documentation

The other pages here cover everything else:

| Page | What's in it |
|---|---|
| [Installation](docs/Installation.md) | Installing, adding the dashboard, coming from IPMI's built-in dashboard, updating and removing |
| [Dashboard](docs/Dashboard.md) | Every tab, and what you can set for each server |
| [Troubleshooting](docs/Troubleshooting.md) | The messages you may see, and what to do |
| [Privacy](docs/Privacy.md) | What the dashboard loads and sends (nothing outside Home Assistant); telemetry; security |
| [Development](docs/Development.md) | How the code is laid out and how it works inside |

## Privacy and Security

There are no accounts, API keys or tracking. The dashboard runs in your browser, reads everything from your own Home
Assistant, and stores no credentials. The one exception it doesn't choose itself is app icons, which TrueNAS Apps
usually gives as addresses on TrueNAS's site. There is no telemetry anywhere in the project: the CI workflows also
switch off the GitHub CLI's opt-out telemetry. See [Privacy](docs/Privacy.md) for the details, and
[SECURITY.md](SECURITY.md) to report a vulnerability.

## Contributing

Bug reports and pull requests are welcome: [open an issue](https://github.com/soullink9/HA-Marketplace-IPMI-Dashboard/issues/new/choose).
The [Development](docs/Development.md) page explains where things live and how it works inside.

## Credits

This project is not affiliated with or endorsed by ASRock Rack or TrueNAS (iXsystems). The icon and the server drawing
are original artwork made for this project.

Everything was written for this project, with help from Claude, Anthropic's AI model.

## License

[MIT License](LICENSE). You may use, copy, change and share this dashboard freely, as long as you keep the copyright notice.
