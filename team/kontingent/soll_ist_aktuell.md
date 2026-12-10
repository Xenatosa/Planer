# Kontingent Soll/Ist – aktueller Stand

**Stand:** Do 10.12.2026 12:10 Europe/Berlin · Epochen Kontingent (Vollmessung 12 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Neuer Grok-Zyklus seit Reset Do 10.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 10.12. 09:43 → Do 17.12. 09:43 | 2,46 h | 168 h | 14 % (Obergrenze, Tag 1) | 22,5 % | +8,5 Pp (Überzug) | 165,5 h |
| Codex 5-h-Fenster | Do 10.12. 10:35 → 15:35 | 1,59 h | 5 h | 31,9 % (linear) | 15,0 % | −16,9 Pp | 3,4 h |
| Codex Woche | Do 10.12. 10:35 → Do 17.12. 10:35 | 1,59 h | 168 h | 0,9 % (linear) | 2,0 % | +1,1 Pp | 166,4 h |
| agy Woche (Gemini 4 Hydrogen) | Mo 07.12. 12:49 → Mo 14.12. 12:49 | 71,35 h | 168 h | 42,5 % (linear) | 99,5 % | +57,0 Pp | 96,6 h |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 13,9 % (10.12.). Hinweis: Die Datei wurde um 11:13 geschrieben, also nach dem Wochen-Reset 09:43. Ein Stand vom ersten Messlauf ab 00:00 ist darin nicht festgehalten; der Verbrauch 00:00–09:43 gehört noch zum alten Zyklus.
- Tagesverbrauch seit Tagesstart: 22,5 − 13,9 = **8,6 Pp** von 14 Pp. Seit Wochen-Reset 09:43 sind 22,5 Pp verbraucht.
- Tempo: 11:13 → 12:10: +8,6 Pp in 0,96 h ≈ **9,0 Pp/h** (Stundenplan 07–22 Uhr: ≈ 0,93 Pp/h).
- Hochrechnung bei diesem Tempo: Tagesbudget (14 Pp seit Tagesstart) gegen **12:47**; 75 % gegen **18:02** heute.
- Stundenplan: seit 07:00 wären ≈ 4,8 Pp erlaubt; seit Tagesstart 11:13 sind schon 8,6 Pp verbraucht.

## Bewertung
- **Grok-Plan:** 22,5 % > Obergrenze 14 % → **Überzug +8,5 Pp**. Größte Anteile am Grok-Verbrauch diese Woche: Epochen Arbeitsliste 29 %, Epochen Kritiker 17 %, Epochen Game Designer 17 %, Epochen Aufseher 9 %, Epochen Sound 7 %, übrige Bots 21 %. Routinen: „Grok-Verbrauch stündlich prüfen“ 1 %, „Kontingent-Messung 4x täglich“ < 1 %, 99 % nicht aus Routinen.
- Schwellen Regel 6 (≥ 50 % vor Sa 00:00, ≥ 90 %): noch nicht erreicht; bei ≈ 9 Pp/h wäre 50 % gegen 15:15 heute erreicht.
- Regel 3: 2 laufende `codex exec`-Jobs (gestartet 11:42 und 11:56), beide 07–22 Uhr → kein Verstoß (Grenze 3).
- Regel 5 Archiv: Routine „Archiv-Runde team (alle 6 h)“ läuft laut Zeitplan 07, 13, 19 Uhr (Cron `0 7-22/6 * * *`), letzter Lauf 09:12 fehlgeschlagen. In der Grok-Aufteilung nach Routine nicht aufgeführt → häufigere Läufe nicht erkennbar, kein Verstoß feststellbar.
- **Codex 5-h-Fenster:** 15 % nach 1,59 h (≈ 9,4 Pp/h). Hochrechnung bis Reset 15:35: ≈ 47 %. **Droht nicht voll zu laufen.**
- **Codex Woche:** 2 %.
- **agy:** 99,5 % verbraucht (1 % übrig), Reset Mo 14.12. 12:49.

## Nicht messbar
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **Grok-Tagesstart ab 00:00:** `grok_tagesstart.txt` enthält nur den Wert von 11:13 (13,9 %).
- **Archiv-Häufigkeit über Verbrauch:** Aufteilung nach Routine listet Epochen Archiv nicht.
- **Nano Banana:** nur Skript-Schätzung (28,13 $ gesamt, unverändert). Fehlt: Stand des Prepaid-Guthabens beim Anbieter.
- **ElevenLabs:** kein lokaler Kostenstand. Fehlt: Abo-/Zeichenstand aus dem ElevenLabs-Konto.
