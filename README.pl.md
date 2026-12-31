# agent-skills-pack

Zestaw własnych, oryginalnych **wtyczek / skilli (`SKILL.md`)** dla agentów AI (Claude Code, Codex i kompatybilnych) — automatyzacja druku 3D (**Anycubic Kobra S1 + ACE Pro**), oszczędzające tokeny wyszukiwanie **SQLite FTS5 (`video-kb`)**, offload GPU **Google Colab (`colab-operator`)**, bezpieczne przetwarzanie **FFmpeg** oraz **Wake-on-LAN dla Proxmox**.

Wszystkie adresy IP, MAC i ścieżki zostały zastąpione neutralnymi placeholderami.

> **Język:** [English (README.md)](README.md) | Polski

## Od skanu do CAD

Skopiuj [scan-to-cad](skills/scan-to-cad/SKILL.md) wraz z folderem do `~/.codex/skills/` lub `~/.claude/skills/`. Podaj cel, program, dwa pomiary i tolerancje. Skill prowadzi przez Fusion, Blender, kontrolę siatki, dobór modeli i tekstur PBR. Nie instaluje aplikacji.

## Walidacja

```bash
python3 scripts/validate_skills.py
```

## Licencja

[MIT License](LICENSE)
