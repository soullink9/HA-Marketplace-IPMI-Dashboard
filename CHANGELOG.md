# Changelog

## 2026.12.21

Initial release. The Home Lab dashboard moves out of the [IPMI](https://github.com/soullink9/HA-Marketplace-IPMI)
integration into an install of its own, so IPMI works without it, and dashboard updates need no restart.

- **The same dashboard:** Overview, a tab per server, and Applications with TrueNAS Apps. It needs the IPMI integration.
- **Already have it from IPMI?** Install this first, then update IPMI to 2026.12.21.2 or newer. Your Home Lab dashboard
  carries on as it is ([Installation](docs/Installation.md#coming-from-ipmis-built-in-dashboard)).
- **New here?** After installing, go to **Settings → Dashboards → Add dashboard → Home Lab (IPMI)**. It is no longer
  created for you.
- **Clearer messages** when IPMI isn't running, or the user isn't an administrator.
