---
name: ks1-ace-print
description: >-
  Slices models headless with Anycubic Slicer Next for a specific ACE Pro slot
  on the Anycubic Kobra S1 Combo (Rinkhals/Moonraker), verifies slot material
  and color live, checks the build plate via camera, and safely starts prints
  without duplicate triggers. Use when slicing for a chosen ACE Pro filament
  slot or starting a print on Kobra S1.
---

# Kobra S1 — ACE Pro Slicing & Print Start

## 1. Sprawdź sloty ACE Pro na żywo (Moonraker)
Przed cięciem sprawdź materiał, kolor i mapowanie narzędzi (`T0`–`T3` ↔ sloty `1`–`4`):
```bash
curl -s --max-time 6 "http://192.0.2.20:7125/printer/objects/query?mmu&mmu_machine" | python3 -m json.tool
```
Zweryfikuj:
- `mmu.gate_status[slot-1] == 1` (filament załadowany),
- `mmu.gate_material[slot-1]` (`PLA`, `PETG`, ... — dobierz odpowiedni preset i symulację komory),
- `mmu.gate_color[slot-1]` (hex RGBA, np. `5B618FFF`),
- `mmu.ttg_map` (standardowo `[0, 1, 2, 3]`, czyli slot 2 = `T1`).

## 2. Cięcie headless pod wybrany slot ACE Pro (`anycubic-slicer`)
- Dla slotu `N` (`1`–`4`) przekaż listę filamentów o długości co najmniej `N` (`--load-filaments "$FIL;$FIL"` dla slotu 2) oraz **1-indeksowane** `--load-filament-ids "N,N"` (po jednej wartości na obiekt STL).
- **`--export-3mf` wymaga nazwy pliku względem `--outputdir`** (ścieżka bezwzględna kończy się błędem `-13` przez podwójne sklejenie katalogu).
- Przykład dla 2 obiektów na slocie 2 (`T1`):
```bash
xvfb-run -a anycubic-slicer \
  --load-settings "$MACH;$PROC" \
  --load-filaments "$FIL;$FIL" \
  --load-filament-ids "2,2" \
  --arrange 1 --ensure-on-bed \
  --slice 0 \
  --export-3mf "model_slot2.3mf" \
  --outputdir "$OUT_DIR" \
  part1.stl part2.stl
```

## 3. Walidacja G-code przed wgraniem
- Sprawdź, że w nagłówku pojawił się właściwy tool change (np. `^T1$`) i prawidłowe `G9111 bedTemp=... extruderTemp=...` oraz wentylatory (`M106 P3 ...`).
- Opcjonalnie po wgraniu potwierdź przez Moonraker: `virtual_sdcard.filament_used_g` (np. `"0.00, 5.77g"` oznacza 100% zużycia ze slotu 2).

## 4. Samodzielna weryfikacja stołu i bezpieczny start druku
Przed wysłaniem pliku i startem wymagaj wyraźnego zlecenia użytkownika. Zweryfikuj, czy narzędzia są dostępne. Nie zmieniaj zasilania bez zgody.
1. Zrób snapshot `kobra cam /tmp/bed_check.jpg` i obejrzyj obraz:
   - płyta robocza Textured PEI jest założona,
   - stół jest całkowicie pusty.
   Jeśli cokolwiek budzi wątpliwości lub brak obrazu — zatrzymaj się i zapytaj użytkownika.
2. Wgraj plik: `kobra upload <plik.gcode>`. Dla większych plików (> 4 MB, gdzie `kobra upload` przekracza timeout 10 s) użyj:
   ```bash
   curl -s --max-time 60 -F "file=@<plik.gcode>" http://192.0.2.20:7125/server/files/upload
   ```
3. Uruchom: `kobra print <nazwa.gcode>`.
4. **Uwaga na timeout 10 s:** `POST /printer/print/start` w Rinkhals często nie zwraca odpowiedzi w 10 s, bo od razu uruchamia `G9111` (homing/czyszczenie/grzanie). **Nie wywołuj `kobra print` ponownie na ślepo** — sprawdź najpierw `kobra status`, `print_stats` i `kobra cam` (co kilka sekund przez ok. 20–30 s), aż zobaczysz `Print: printing` lub rosnące temperatury docelowe.
5. Po starcie ustaw timer `schedule` na **`czas_ze_slicera + 6–10 min`** (na nagrzewanie, czyszczenie dyszy, homing/kalibrację `G9111` oraz początek studzenia — np. dla `36 min` druku ustaw ok. `43–46 min`), potem ponawiaj co 3–5 min aż `print_stats.state` to `complete`/`standby` i dysza `< 50 °C`, po czym wykonaj `kobra safe-off` (`switch.plug`).

## 5. Szybka checklista geometrii funkcjonalnej (SKÅDIS / LEGO)
- **Trzpienie obrotowe (np. SKÅDIS twist-lock w szczelinie `5.0 mm`):** przekątna kwadratu blokuje obrót (`√2 × 4.7 = 6.65 mm > 5.0 mm`). Używaj przekroju ośmiokątnego/cylindrycznego o średnicy okręgu opisanego `≤ 4.85 mm` oraz fazowanych końców flanszy.
- **Wypustki LEGO (KS1, PLA, dysza `0.4 mm`, warstwa `0.12 mm`):** nominalne `4.80 mm` z `flow 0.96` i dużą fazą wychodzi za luźne pod obciążeniem; jako ciaśniejszy punkt wyjścia stosuj `4.92–4.94 mm` + małą fazę `0.10 mm` + `flow 0.99` (zachowując `xy_hole_compensation` np. `0.08 mm` dla otworów/gniazd).
