# agent-skills-pack

[English](README.md) · **Polski**

Wybierz zadanie i skopiuj jego folder do katalogu skilli agenta. W instrukcjach znajdziesz kroki i warunki, które warto sprawdzić przed uruchomieniem poleceń.

[Room to 3D](skills/room-to-3d/SKILL.md) opisuje pięć narzędzi do pracy z wnętrzami. [Otwórz przykładową scenę](https://dyskhitachi.github.io/kobra-s1-toolkit/?lang=pl).

**Stale rozwijam ten projekt.** [Napisz do mnie na GitHubie](https://github.com/DyskHITACHI/agent-skills-pack/issues/new?template=help.md) po polsku lub angielsku. Podaj wersję, kroki i oczekiwany wynik. Usuń z logów klucze, adresy i dane osobowe. [Luki bezpieczeństwa zgłoś prywatnie](https://github.com/DyskHITACHI/agent-skills-pack/security/advisories/new).

## Jak wykorzystać projekt

Zacznij od jednej instrukcji. Zapytaj `scan-to-cad`, jakich wymiarów uchwytu brakuje. Przed modelowaniem porównaj listę z częścią. Pracownia może na tej podstawie przygotować wspólną procedurę kontroli.

| Problem | Co sprawdzić |
| --- | --- |
| Agent nie widzi instrukcji | Zachowaj nazwę folderu i plik SKILL.md. Sprawdź katalog klienta i rozpocznij nową sesję. |
| Brak polecenia | Sprawdź instalację programu. Sam plik instrukcji nie instaluje narzędzi. |
| Przykładowy adres nie działa | Zastąp przykładowe dane lokalnie. Dane logowania przechowuj poza instrukcją. |

## Od skanu do CAD

Skopiuj [scan-to-cad](skills/scan-to-cad/SKILL.md) wraz z folderem do `~/.codex/skills/` lub `~/.claude/skills/`. Podaj cel, program, dwa pomiary i tolerancje. Skill prowadzi przez Fusion, Blender, kontrolę siatki, dobór modeli i tekstur PBR. Nie instaluje aplikacji.

## Walidacja

```bash
python3 scripts/validate_skills.py
```

## Licencja

[MIT License](LICENSE)
