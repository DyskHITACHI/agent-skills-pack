---
name: kobra-s1
description: Plan, inspect and verify a print for an Anycubic Kobra S1 with Moonraker and optional ACE Pro.
---

# Kobra S1

- Confirm the actual machine, nozzle, material, plate and available commands. For the companion toolkit see https://github.com/DyskHITACHI/kobra-s1-toolkit. Keep credentials, LAN addresses and camera images private.
- For reverse engineering, use the Scan to CAD guide. Check units, critical fits, load direction and two independent dimensions. Validate a small fit coupon first.
- Work on a copy of the slicer profile. Inspect layer preview, first layer contact, overhangs, tool selection and temperatures. For consistent surface finish disable combined infill and keep visible wall speed stable.
- For large flat PLA parts, consider a 60 °C bed, reduced auxiliary airflow and a 5–8 mm outer brim as starting points. Check filament guidance and actual adhesion. Tune supports on representative overhangs.
- If installed, run `kobra-preflight part.gcode`. Report unresolved warnings, time, filament mass and required spool reserve. A clean report does not verify physical clearance.
- Require explicit authorization before sending files, starting or interrupting a print, changing profiles or switching power. Check current status and a clear bed image before starting. Confirm the correct plate is installed and empty. Stop before starting if uncertain.
- Never repeat a start after a timeout without checking printer state. For authorized shutdown, verify completion and cooling first. Keep power on if readings are unavailable.
