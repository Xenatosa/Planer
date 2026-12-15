# Kontingent Soll/Ist – aktueller Stand

**Stand:** Di 15.12.2026 08:05 Europe/Berlin · Epochen Kontingent (Vollmessung 8 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus seit Reset Do 10.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 10.12. 09:43 → Do 17.12. 09:43 | 118,4 h | 168 h | 84 % (Obergrenze, Tag 6) | 46,5 % | −37,5 Pp | 49,6 h |
| Codex 5-h-Fenster | Di 15.12. 07:03 → Di 15.12. 12:03 | ca. 1,0 h (Eintrag 08:00) | 5 h | – | 4,0 % (Eintrag 08:00) | – | bis 12:03 |
| Codex Woche | Sa 12.12. 14:50 → Sa 19.12. 14:50 | 65,3 h | 168 h | 38,8 % (linear) | 8,0 % | −30,8 Pp | 102,8 h |
| agy Woche (Gemini 4 Hydrogen) | angezeigter Reset Di 22.12. 08:04, wandert mit der Abfrage | nicht bestimmbar | 168 h | nicht bestimmbar | 0 % | – | angezeigt ca. 7 Tage |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 45,8 % (15.12., Datei 00:07).
- Tagesverbrauch: 46,5 % − 45,8 % = **0,7 Pp von 14 Pp** → **im Tagesbudget**, noch 13,3 Pp bis zur Grenze. Kein Sparbetrieb.
- Stundenwert 07:45: 46,2 % → seitdem +0,3 Pp in ca. 0,3 h ≈ **0,9 Pp/h**.
- Tempo seit Tagesstart 00:07 (45,8 %) → 08:05 (46,5 %): +0,7 Pp in ca. 8,0 h ≈ **0,09 Pp/h**.
- Hochrechnung Tagesbudget 14 Pp (Rest 13,3 Pp): beim Tempo seit Tagesstart heute nicht erreicht. Beim kurzen Tempo seit 07:45 (≈ 0,9 Pp/h) gegen 23 Uhr, also am Tagesende, falls dieses Tempo anhielte.
- Hochrechnung 75 % (Rest 28,5 Pp): beim Tempo seit Tagesstart nicht vor dem Reset Do 17.12. 09:43. Beim Tempo seit 07:45 in ca. 32 h, etwa Mi 16.12. abends, vor dem Reset. Nach So 22:00 gilt die Obergrenze 100 %.
- Hochrechnung 50 % (Regel 6, Rest 3,5 Pp): noch nicht erreicht. Beim Tempo seit 07:45 in ca. 4 h, etwa gegen 12 Uhr heute, also vor Samstag. Beim Tempo seit Tagesstart erst in ca. 40 h.

## Bewertung
- **Grok-Plan:** 46,5 % ≤ Obergrenze 84 % → **im Rahmen**, Abstand −37,5 Pp.
- Tagesbudget: 0,7 von 14 Pp verbraucht.
- Aufteilung nach Bot diese Woche: Epochen Kritiker 22 %, Epochen Arbeitsliste 21 %, New Bot 14 %, Epochen Game Designer 12 %, Epochen Aufseher 7 %, übrige Bots 24 %.
- Routinen: „Kontingent-Messung 4x täglich“ 3 % (≈ 28 Läufe/Woche), „Grok-Verbrauch stündlich prüfen“ 2 % (≈ 238/Woche), „Araor online für Freitag-APK“ 2 % (≈ 112/Woche), „Archiv-Runde team (alle 6 h)“ 1 % (≈ 21/Woche), „Unabhängige Kontingent-Kontrolle“ 1 % (≈ 21/Woche).
- Aufteilung nach Tag (UTC): Do 10.12. 66 %, Fr 11.12. 2 %, Sa 12.12. 2 %, So 13.12. 1 %, Mo 14.12. 28 %, Di 15.12. 1 %.
- Regel 6 (≥ 50 % vor Samstag oder ≥ 90 % insgesamt): nicht erreicht (46,5 %).
- Regel 3: 1 laufender `codex exec`-Job (skins_dorfkarte/j14, seit 07:54) → kein Verstoß (Grenze 3, nur 07–22 Uhr). Messung um 08:05, innerhalb 07–22 Uhr.
- Regel 5 Archiv: „Archiv-Runde team (alle 6 h)“ mit 1 % und ca. 21 Läufen/Woche. Ein 6-h-Takt sind ca. 28 Läufe/Woche. Nicht deutlich häufiger → kein Verstoß feststellbar.
- **Codex 5-h-Fenster:** 4,0 % laut Eintrag 08:00, Reset 12:03. Seit Fensterbeginn 07:03 etwa 4 Pp in knapp 1 h. Bis zum Reset keine Drohung, vollzulaufen, aus diesem Stand.
- **Codex Woche:** 8,0 %, unter linear 38,8 %. Reset Sa 19.12. 14:50.
- **agy:** 0 % verbraucht (100 % übrig). Angezeigter Reset Di 22.12. 08:04; der Zeitpunkt verschob sich zwischen zwei Abfragen mit der Uhrzeit, daher kein festes lineares Soll.

## Nicht messbar
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **agy lineares Soll:** angezeigter Reset wandert mit der Abfrage, solange nichts verbraucht ist. Fehlt: ein fester Zyklusbeginn.
- **Bezahlte APIs:** nur Log-/Skripstände, kein Live-Zähler.
