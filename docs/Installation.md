# Installation

**Needs:** Home Assistant 2026.11 or newer, and the [IPMI](https://github.com/soullink9/HA-Marketplace-IPMI)
integration with at least one server added. The dashboard gets everything it shows from it.

## 1. Install the files

### From Gitea Marketplace

Open **Gitea Marketplace → Dashboard cards**, choose **IPMI Dashboard** and **Install**. No restart is needed.

### From the Marketplace

Open [this repository in the Marketplace](https://my.home-assistant.io/redirect/marketplace_repository/?owner=soullink9&repository=HA-Marketplace-IPMI-Dashboard&category=plugin),
or add `https://github.com/soullink9/HA-Marketplace-IPMI-Dashboard` as a repository of type **Dashboard**, and install
it. If it's the first dashboard card you ever install, the Marketplace may ask for a restart, once.

Install it from one marketplace, not both.

### By hand

1. Download `ipmi-dashboard.zip` from the latest release and unzip it into `/config/www/ipmi-dashboard/` (you get
   `/config/www/ipmi-dashboard/ipmi-dashboard.js` with two more files next to it). If `/config/www/` is new, restart
   Home Assistant.
2. Go to **Settings → Dashboards → ⋮ → Resources → Add resource**, enter
   `/local/ipmi-dashboard/ipmi-dashboard.js?v=1` and choose **JavaScript module**. After an update, raise the number at
   the end so browsers load the new files.

If your resources are kept in YAML, add the same address under `lovelace: resources:` with `type: module`. The
marketplaces don't change YAML resources either.

## 2. Add the dashboard

Go to **Settings → Dashboards → Add dashboard** and choose **Home Lab (IPMI)**, under Community dashboards at the end
of the list. Then:

- **Title:** Home Lab, or any name you like.
- **Icon:** `mdi:server-network` suits it.
- **Admin-only:** turn it on. The dashboard has your servers' power buttons and only works for administrators, so this
  keeps it out of everyone else's sidebar.

It's in the sidebar straight away, and lays itself out from then on.

## Coming from IPMI's built-in dashboard

IPMI releases before 2026.12.21.2 had this dashboard built in and created it for you. That dashboard keeps working,
with its place in the sidebar and any changes you made:

1. Install IPMI Dashboard first (step 1 above). It's fine next to the built-in one.
2. Then update IPMI and restart Home Assistant.
3. Reload your browser. There's no need to add the dashboard again.

If you updated IPMI first, the dashboard shows "Timeout waiting for strategy element" until you install IPMI Dashboard
and reload the page. Nothing is lost. If you don't want the dashboard any more, delete it under **Settings →
Dashboards**.

## Updating

Updates show up in the marketplace you installed it from. They need no restart: install the update and reload your
browser. The [changelog](../CHANGELOG.md) says what changed.

## Removing

1. **Settings → Dashboards → Home Lab → ⋮ → Delete**.
2. Remove **IPMI Dashboard** in the marketplace you installed it from, which also removes its dashboard resource (by
   hand: delete the resource and the `/config/www/ipmi-dashboard/` folder).

The IPMI integration, its entities and its dashboard settings stay as they are.
