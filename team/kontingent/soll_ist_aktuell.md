# Kontingent Soll/Ist – aktueller Stand

**Stand:** Mi 16.12.2026 12:09 Europe/Berlin · Epochen Kontingent (Vollmessung 12 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus seit Reset Do 10.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 10.12. 09:43 → Do 17.12. 09:43 | 146,4 h | 168 h | 98 % (Obergrenze, Tag 7) | 58,8 % | −39,2 Pp | 21,6 h |
| Codex 5-h-Fenster | bis 12:00 (07:00 → 12:00), danach neues Fenster | – | 5 h | – | aktuell nicht messbar; letzter Eintrag 11:15: 23,0 % | – | altes Fenster 12:00 zurückgesetzt |
| Codex Woche | Mi 16.12. 07:00 → Mi 23.12. 07:00 | 5,1 h | 168 h | 3,1 % (linear) | 4,0 % (Eintrag 11:15) | +0,9 Pp | 162,9 h |
| agy Woche (Gemini 4 Hydrogen) | angezeigter Reset Mi 23.12. 12:08, wandert mit der Abfrage | nicht bestimmbar | 168 h | nicht bestimmbar | 0 % | – | angezeigt ca. 7 Tage |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 50,2 % (16.12., Datei 00:16).
- Tagesverbrauch: 58,8 % − 50,2 % = **8,6 Pp von 14 Pp** → **im Tagesbudget**, noch 5,4 Pp bis zur Grenze. Kein Sparbetrieb.
- Stundenwert 11:38: 58,8 % → bis 12:08 +0,0 Pp.
- Tempo seit 08:04 (52,2 %) → 12:08 (58,8 %): +6,6 Pp in ca. 4,1 h ≈ **1,62 Pp/h**.
- Tempo seit Tagesstart 00:16 (50,2 %) → 12:08 (58,8 %): +8,6 Pp in ca. 11,9 h ≈ **0,73 Pp/h**.
- Stundenplan (Ergänzung 10.12. 10:28, 14 Pp auf 07–22 Uhr ≈ 0,93 Pp/h): seit 07:00 ca. 5,1 h → Plan ca. 4,8 Pp; Tagesverbrauch 8,6 Pp liegt ca. 3,8 Pp darüber (mehr als 2 Pp). Tempo seit 08:04 ca. 1,62 Pp/h liegt über 1,5 Pp/h.
- Hochrechnung Tagesbudget 14 Pp (Rest 5,4 Pp): beim Tempo seit 08:04 (ca. 1,62 Pp/h) gegen ca. **15:30**, beim Tagesdurchschnitt (ca. 0,73 Pp/h) gegen ca. 19:30. Seit 11:38 kein weiterer Anstieg.
- Hochrechnung 75 % (Rest 16,2 Pp): beim Tempo seit 08:04 in ca. 10 h (ca. 22:10 heute), beim Tagesdurchschnitt in ca. 22 h (nach dem Reset Do 17.12. 09:43).
- Regel 6: 50 % bereits am Di 15.12. erreicht (vor Samstag 00:00), Stand jetzt 58,8 %. 90 % nicht erreicht.

## Bewertung
- **Grok-Plan:** 58,8 % ≤ Obergrenze 98 % → **im Rahmen**, Abstand −39,2 Pp.
- Tagesbudget: 8,6 von 14 Pp verbraucht. Warnung: Tagesbudget könnte heute Nachmittag erreicht werden, falls das Tempo von 08–12 Uhr anhält.
- Aufteilung nach Bot diese Woche: New Bot 19 %, Epochen Kritiker 19 %, Epochen Arbeitsliste 17 %, Epochen Game Designer 9 %, Epochen Aufseher 7 %, übrige Bots 29 %.
- Routinen: „Kontingent-Messung 4x täglich“ 3 % (≈ 28 Läufe/Woche), „Grok-Verbrauch stündlich prüfen“ 2 % (≈ 238/Woche), „Araor online für Freitag-APK“ 1 % (≈ 112/Woche), „Archiv-Runde team (alle 6 h)“ 1 % (≈ 21/Woche), „Unabhängige Kontingent-Kontrolle“ 1 % (≈ 21/Woche). Nicht aus Routinen: 90 %.
- Regel 3: kein laufender `codex exec`-Prozess → kein Verstoß (Grenze 3, nur 07–22 Uhr). Messung um 12:09, innerhalb 07–22 Uhr.
- Regel 5 Archiv: „Archiv-Runde team (alle 6 h)“ mit 1 % und ca. 21 Läufen/Woche. Ein 6-h-Takt sind ca. 28 Läufe/Woche. Nicht deutlich häufiger → kein Verstoß feststellbar.
- **Codex 5-h-Fenster:** letzter Eintrag 11:15 mit 23,0 %, Reset des Fensters 12:00. Das Fenster lief nicht voll. Stand des neuen Fensters nicht messbar, weil seit 12:00 keine Codex-Sitzung einen `rate_limits`-Eintrag geschrieben hat.
- **Codex Woche:** 4,0 % laut Eintrag 11:15, 0,9 Pp über linear 3,1 %. Reset Mi 23.12. 07:00.
- **agy:** 0 % verbraucht (100 % übrig). Angezeigter Reset Mi 23.12. 12:08; der Zeitpunkt liegt etwa 7 Tage nach der Abfrage, daher kein festes lineares Soll.

## Nicht messbar
- **Codex 5-h-Fenster nach 12:00:** kein `rate_limits`-Eintrag seit dem Reset. Fehlt: eine Codex-Sitzung nach 12:00.
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **agy lineares Soll:** angezeigter Reset wandert mit der Abfrage, solange nichts verbraucht ist. Fehlt: ein fester Zyklusbeginn.
- **Bezahlte APIs:** nur Log-/Skriptstände, kein Live-Zähler.
