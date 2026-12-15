# Kontingent Soll/Ist – aktueller Stand

**Stand:** Di 15.12.2026 12:07 Europe/Berlin · Epochen Kontingent (Vollmessung 12 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus seit Reset Do 10.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 10.12. 09:43 → Do 17.12. 09:43 | 122,4 h | 168 h | 84 % (Obergrenze, Tag 6) | 50 % | −34,0 Pp | 45,6 h |
| Codex 5-h-Fenster | vorheriges Fenster bis Di 15.12. 12:03 | – | 5 h | – | nicht messbar nach Reset 12:03 (letzter Eintrag 10:49: 14,0 %) | – | vorheriges Fenster um 12:03 zurückgesetzt |
| Codex Woche | Sa 12.12. 14:50 → Sa 19.12. 14:50 | 69,3 h | 168 h | 41,2 % (linear) | 9,0 % (Eintrag 10:49) | −32,2 Pp | 98,7 h |
| agy Woche (Gemini 4 Hydrogen) | angezeigter Reset Di 22.12. 12:06, wandert mit der Abfrage | nicht bestimmbar | 168 h | nicht bestimmbar | 0 % | – | angezeigt ca. 7 Tage |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 45,8 % (15.12., Datei 00:07).
- Tagesverbrauch: 50 % − 45,8 % = **4,2 Pp von 14 Pp** → **im Tagesbudget**, noch 9,8 Pp bis zur Grenze. Kein Sparbetrieb.
- Stundenwert 11:41: 49,9 % → bis 12:07 +0,1 Pp in ca. 0,4 h.
- Tempo seit 08:05 (46,5 %) → 12:07 (50 %): +3,5 Pp in ca. 4,0 h ≈ **0,87 Pp/h**.
- Tempo seit Tagesstart 00:07 (45,8 %) → 12:07 (50 %): +4,2 Pp in ca. 12,0 h ≈ **0,35 Pp/h**.
- Hochrechnung Tagesbudget 14 Pp (Rest 9,8 Pp): beim Tempo seit 08:05 in ca. 11 h, etwa gegen 23 Uhr, also am Tagesende. Beim Tempo seit Tagesstart heute nicht erreicht.
- Hochrechnung 75 % (Rest 25 Pp): beim Tempo seit 08:05 in ca. 29 h, etwa Mi 16.12. gegen 17 Uhr, vor dem Reset Do 17.12. 09:43. Beim Tempo seit Tagesstart nicht vor dem Reset. Nach So 22:00 gilt die Obergrenze 100 %.
- Regel 6: **50 % erreicht** am Di 15.12., also vor Samstag 00:00.

## Bewertung
- **Grok-Plan:** 50 % ≤ Obergrenze 84 % → **im Rahmen**, Abstand −34,0 Pp.
- Tagesbudget: 4,2 von 14 Pp verbraucht.
- Aufteilung nach Bot diese Woche: Epochen Kritiker 22 %, Epochen Arbeitsliste 20 %, New Bot 18 %, Epochen Game Designer 11 %, Epochen Aufseher 7 %, übrige Bots 22 %.
- Routinen: „Kontingent-Messung 4x täglich“ 3 % (≈ 28 Läufe/Woche), „Grok-Verbrauch stündlich prüfen“ 2 % (≈ 238/Woche), „Araor online für Freitag-APK“ 2 % (≈ 112/Woche), „Archiv-Runde team (alle 6 h)“ 1 % (≈ 21/Woche), „Unabhängige Kontingent-Kontrolle“ 1 % (≈ 21/Woche).
- Aufteilung nach Tag (UTC): Do 10.12. 61 %, Fr 11.12. 2 %, Sa 12.12. 2 %, So 13.12. 1 %, Mo 14.12. 26 %, Di 15.12. 8 %.
- Regel 6 (≥ 50 % vor Samstag oder ≥ 90 % insgesamt): **erreicht**, 50 % am Dienstag. Meldung an New Bot.
- Regel 3: kein laufender `codex exec`-Job → kein Verstoß (Grenze 3, nur 07–22 Uhr). Messung um 12:07, innerhalb 07–22 Uhr.
- Regel 5 Archiv: „Archiv-Runde team (alle 6 h)“ mit 1 % und ca. 21 Läufen/Woche. Ein 6-h-Takt sind ca. 28 Läufe/Woche. Nicht deutlich häufiger → kein Verstoß feststellbar.
- **Codex 5-h-Fenster:** letzter Eintrag 10:49 zeigte 14,0 % im Fenster, das um 12:03 zurückgesetzt wurde. Seit dem Reset keine Codex-Sitzung, daher aktueller Stand nicht messbar. Das vorherige Fenster lief nicht voll. Keine Drohung erkennbar.
- **Codex Woche:** 9,0 % laut Eintrag 10:49, unter linear 41,2 %. Reset Sa 19.12. 14:50.
- **agy:** 0 % verbraucht (100 % übrig). Angezeigter Reset Di 22.12. 12:06; der Zeitpunkt verschob sich zwischen zwei Abfragen mit der Uhrzeit, daher kein festes lineares Soll.

## Nicht messbar
- **Codex 5-h-Fenster nach Reset 12:03:** kein `rate_limits`-Eintrag nach dem Reset. Fehlt: eine Codex-Sitzung nach 12:03.
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **agy lineares Soll:** angezeigter Reset wandert mit der Abfrage, solange nichts verbraucht ist. Fehlt: ein fester Zyklusbeginn.
- **Bezahlte APIs:** nur Log-/Skriptstände, kein Live-Zähler.
