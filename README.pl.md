# agent-skills-pack

[English](README.md) · **Polski**

Wybierz zadanie i skopiuj jego folder do katalogu skilli agenta. W instrukcjach znajdziesz kroki i warunki, które warto sprawdzić przed uruchomieniem poleceń.

[Room to 3D](skills/room-to-3d/SKILL.md) opisuje pięć narzędzi do pracy z wnętrzami. [Otwórz przykładową scenę](https://dyskhitachi.github.io/kobra-s1-toolkit/?lang=pl).

## Od skanu do CAD

Skopiuj [scan-to-cad](skills/scan-to-cad/SKILL.md) wraz z folderem do `~/.codex/skills/` lub `~/.claude/skills/`. Podaj cel, program, dwa pomiary i tolerancje. Skill prowadzi przez Fusion, Blender, kontrolę siatki, dobór modeli i tekstur PBR. Nie instaluje aplikacji.

## Walidacja

```bash
python3 scripts/validate_skills.py
```

## Licencja

[MIT License](LICENSE)
