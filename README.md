# agent-skills-pack

[![License: MIT](https://img.shields.io/badge/License-MIT-22C55E.svg)](LICENSE)
[![CI](https://github.com/DyskHITACHI/agent-skills-pack/actions/workflows/ci.yml/badge.svg)](https://github.com/DyskHITACHI/agent-skills-pack/actions/workflows/ci.yml)

**Original, self-hosted AI coding agent skills (`SKILL.md`)** for Claude Code, Codex, and compatible agents — focused on **3D printing automation (Anycubic Kobra S1 + ACE Pro)**, **token-saving local FTS5 video RAG**, **multi-account Google Colab GPU offloading**, **FFmpeg media processing**, and **Proxmox Wake-on-LAN**.

> **Language:** English | [Polski (README.pl.md)](README.pl.md)

## Included Original Skills

| Skill | Purpose |
| :--- | :--- |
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
