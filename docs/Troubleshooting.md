# Troubleshooting

**"Timeout waiting for strategy element ll-strategy-dashboard-ipmi-homelab"**: Home Assistant has the Home Lab
dashboard but not the files behind it.
- Install IPMI Dashboard ([Installation](Installation.md)) and reload the page. IPMI no longer has it built in.
- If it is installed, check **Settings → Dashboards → ⋮ → Resources** lists `ipmi-dashboard.js` as a JavaScript module.
- The companion app and browsers can hold on to old files: reload the page, or clear the app's frontend cache.

**"The Home Lab dashboard needs the IPMI integration…"**: Home Assistant isn't running IPMI.
- Install or update [IPMI](https://github.com/soullink9/HA-Marketplace-IPMI), restart, and add a server.
- Just after a restart, IPMI may not have started yet: reload the page in a minute.

**"The Home Lab dashboard is for administrators only"**: you're signed in as a user who isn't an administrator. Turn
on **Admin-only** for the dashboard under **Settings → Dashboards** to keep it out of other users' sidebars.

**Home Lab (IPMI) isn't listed under Add dashboard**: it's at the end of the list, under Community dashboards. If it's
missing, reload the page, then check the resource as above.

**No Applications tab**: it needs [TrueNAS Apps](https://github.com/soullink9/HA-Marketplace-TrueNAS-Apps) 1.5.0 or
newer, set up and loaded.

**A value or a server is missing, or wrong**: the dashboard shows what the IPMI integration gives it. Check the entity
on the server's device page and the server's **Configure** form first, then IPMI's
[Troubleshooting](https://github.com/soullink9/HA-Marketplace-IPMI/blob/main/docs/Troubleshooting.md). Uptime shows —
until you choose an uptime sensor there, because a BMC can't tell.

**Which version is my browser running?** Its developer console (F12) says "IPMI Dashboard" and the version once a
dashboard has loaded. If that's older than the installed one, reload the page without its cache (Ctrl+Shift+R, or
Cmd+Shift+R on a Mac).
