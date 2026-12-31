---
name: proxmox-wol
description: Check Wake-on-LAN prerequisites for a Proxmox host and diagnose wake failures on a trusted LAN.
---

# Proxmox Wake-on-LAN

1. Confirm the target and the user's permission to wake it. Keep hardware addresses and network details local.
2. On the running host, use `ip -br link` and `bridge link` to identify the physical Ethernet interface behind the bridge. Use `ethtool <interface>` to inspect support and current Wake-on settings. Look for magic-packet support (g).
3. If disabled, explain the firmware and interface settings. Get approval before changing either. Check persistence after a planned restart. Never shut down the host to test without an explicit request.
4. Send a magic packet from an authorized LAN peer using `wakeonlan <MAC>`. Check the expected service after the usual boot time. Lack of a ping response alone is inconclusive.
5. For remote use, prefer an authenticated VPN to a trusted LAN relay. Do not expose broadcast forwarding or the management interface to the public internet.
