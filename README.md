# agent-skills-pack

**English** · [Polski](README.pl.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-22C55E.svg)](LICENSE)
[![CI](https://github.com/DyskHITACHI/agent-skills-pack/actions/workflows/ci.yml/badge.svg)](https://github.com/DyskHITACHI/agent-skills-pack/actions/workflows/ci.yml)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/DyskHITACHI/agent-skills-pack/badge)](https://scorecard.dev/viewer/?uri=github.com/DyskHITACHI/agent-skills-pack)

Copy the folder for the task you need into your agent’s skills directory. Each guide lists what to check before you run a command.

**I’m actively developing this project.** [Send me a question, bug report or idea](https://github.com/DyskHITACHI/agent-skills-pack/issues/new?template=help.md) in English or Polish. Include the version, steps and expected result. Remove keys, addresses and personal details. [Report vulnerabilities privately](https://github.com/DyskHITACHI/agent-skills-pack/security/advisories/new).

## What you can do

Start with one skill. For example, ask `scan-to-cad` which measurements are missing for a bracket. Compare its checklist with the real part before modeling. A workshop could adapt the checklist into a shared review routine.

| Problem | What to check |
| --- | --- |
| Skill missing | Keep the folder name and SKILL.md together. Check the client’s skill directory and start a new session. |
| Command unavailable | Check the required companion program separately. Copying instructions does not install binaries. |
| Example address fails | Replace documentation placeholders locally. Keep credentials outside the skill. |

## Included Original Skills

| Skill | Purpose |
| :--- | :--- |
| [`room-to-3d`](skills/room-to-3d/SKILL.md) | Choose between room reconstruction, furniture generation, Blender editing and [GLB preview](https://dyskhitachi.github.io/kobra-s1-toolkit/) |
| [`scan-to-cad`](skills/scan-to-cad/SKILL.md) | Measured Fusion and Blender workflows, mesh validation, model search and PBR licensing |
| [`kobra-s1`](skills/kobra-s1/SKILL.md) | Workflows for Anycubic Kobra S1 + ACE Pro, Moonraker CLI, headless slicing, chamber & FEA simulation |
| [`ks1-ace-print`](skills/ks1-ace-print/SKILL.md) | Live ACE Pro slot verification (`mmu.gate_status`), headless multi-slot slicing, bed camera check, safe print start |
| [`video-kb`](skills/video-kb/SKILL.md) | Token-saving SQLite FTS5 YouTube transcript search & auto-ingestion workflow (pairs with [`videokb-mcp`](https://github.com/DyskHITACHI/videokb-mcp)) |
| [`colab-operator`](skills/colab-operator/SKILL.md) | Offloading heavy GPU/ML/Blender tasks to Google Colab via multi-account failover (pairs with [`colab-pool`](https://github.com/DyskHITACHI/colab-pool)) |
| [`ffmpeg-video`](skills/ffmpeg-video/SKILL.md) | Safe non-destructive FFmpeg inspection, trimming, H.264 compression, frame extraction, and audio export |
| [`proxmox-wol`](skills/proxmox-wol/SKILL.md) | Wake-on-LAN configuration for Proxmox hosts across double-NAT / CGNAT networks |

Also includes [`scripts/skill-find.sh`](scripts/skill-find.sh) (zero-token CLI wrapper for finding community skills) and [`scripts/validate_skills.py`](scripts/validate_skills.py) (frontmatter + privacy CI validator).

## Install

Copy any folder from `skills/` into your agent's skills directory (for example `~/.codex/skills/` or `~/.claude/skills/`), then replace placeholder tokens such as `<PRINTER_IP>` / `192.0.2.20` with your own environment values.

## Validate

```bash
python3 scripts/validate_skills.py
```

## License

[MIT License](LICENSE)
