# Kontingent Soll/Ist – aktueller Stand

**Stand:** Di 15.12.2026 16:04 Europe/Berlin · Epochen Kontingent (Vollmessung 16 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus seit Reset Do 10.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 10.12. 09:43 → Do 17.12. 09:43 | 126,4 h | 168 h | 84 % (Obergrenze, Tag 6) | 50,1 % | −33,9 Pp | 41,6 h |
| Codex 5-h-Fenster | vorheriges Fenster bis Di 15.12. 12:03 | – | 5 h | – | nicht messbar nach Reset 12:03 (letzter Eintrag 10:49: 14,0 %) | – | vorheriges Fenster um 12:03 zurückgesetzt |
| Codex Woche | Sa 12.12. 14:50 → Sa 19.12. 14:50 | 73,2 h | 168 h | 43,6 % (linear) | 9,0 % (Eintrag 10:49) | −34,6 Pp | 94,8 h |
| agy Woche (Gemini 4 Hydrogen) | angezeigter Reset Di 22.12. 16:04, wandert mit der Abfrage | nicht bestimmbar | 168 h | nicht bestimmbar | 0 % | – | angezeigt ca. 7 Tage |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 45,8 % (15.12., Datei 00:07).
- Tagesverbrauch: 50,1 % − 45,8 % = **4,3 Pp von 14 Pp** → **im Tagesbudget**, noch 9,7 Pp bis zur Grenze. Kein Sparbetrieb.
- Stundenwert 15:46: 50,1 % → bis 16:04 unverändert.
- Tempo seit 12:07 (50 %) → 16:04 (50,1 %): +0,1 Pp in ca. 4,0 h ≈ **0,03 Pp/h**.
- Tempo seit Tagesstart 00:07 (45,8 %) → 16:04 (50,1 %): +4,3 Pp in ca. 16,0 h ≈ **0,27 Pp/h**.
- Hochrechnung Tagesbudget 14 Pp (Rest 9,7 Pp): beim Tempo seit 12:07 nicht heute erreichbar; beim Tempo seit Tagesstart in ca. 36 h, also nicht heute.
- Hochrechnung 75 % (Rest 24,9 Pp): beim Tempo seit Tagesstart in ca. 92 h, nach dem Reset Do 17.12. 09:43. Beim Tempo seit 12:07 ebenfalls nicht vor dem Reset. Nach So 22:00 gilt die Obergrenze 100 %.
- Regel 6: **50 % erreicht** am Di 15.12. (seit 12:07), also vor Samstag 00:00. Stand jetzt 50,1 %.

## Bewertung
- **Grok-Plan:** 50,1 % ≤ Obergrenze 84 % → **im Rahmen**, Abstand −33,9 Pp.
- Tagesbudget: 4,3 von 14 Pp verbraucht.
- Aufteilung nach Bot diese Woche: Epochen Kritiker 22 %, Epochen Arbeitsliste 20 %, New Bot 17 %, Epochen Game Designer 11 %, Epochen Aufseher 7 %, übrige Bots 23 %.
- Routinen: „Kontingent-Messung 4x täglich“ 3 % (≈ 28 Läufe/Woche), „Grok-Verbrauch stündlich prüfen“ 2 % (≈ 238/Woche), „Araor online für Freitag-APK“ 1 % (≈ 112/Woche), „Archiv-Runde team (alle 6 h)“ 1 % (≈ 21/Woche), „Unabhängige Kontingent-Kontrolle“ 1 % (≈ 21/Woche). Nicht aus einer Routine: 91 %.
- Regel 6 (≥ 50 % vor Samstag oder ≥ 90 % insgesamt): **erreicht**, 50 % seit Dienstag 12:07. Bereits in der Messung 12:07 vermerkt.
- Regel 3: kein laufender `codex exec`-Job → kein Verstoß (Grenze 3, nur 07–22 Uhr). Messung um 16:04, innerhalb 07–22 Uhr.
- Regel 5 Archiv: „Archiv-Runde team (alle 6 h)“ mit 1 % und ca. 21 Läufen/Woche. Ein 6-h-Takt sind ca. 28 Läufe/Woche. Nicht deutlich häufiger → kein Verstoß feststellbar.
- **Codex 5-h-Fenster:** letzter Eintrag 10:49 zeigte 14,0 % im Fenster, das um 12:03 zurückgesetzt wurde. Seit dem Reset keine Codex-Sitzung, daher aktueller Stand nicht messbar. Das vorherige Fenster lief nicht voll. Keine Drohung erkennbar, weil seitdem kein Codex-Lauf stattfand.
- **Codex Woche:** 9,0 % laut Eintrag 10:49, unter linear 43,6 %. Reset Sa 19.12. 14:50.
- **agy:** 0 % verbraucht (100 % übrig). Angezeigter Reset Di 22.12. 16:04; der Zeitpunkt liegt etwa 7 Tage nach der Abfrage, daher kein festes lineares Soll.

## Nicht messbar
- **Codex 5-h-Fenster nach Reset 12:03:** kein `rate_limits`-Eintrag nach dem Reset. Fehlt: eine Codex-Sitzung nach 12:03.
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **agy lineares Soll:** angezeigter Reset wandert mit der Abfrage, solange nichts verbraucht ist. Fehlt: ein fester Zyklusbeginn.
- **Bezahlte APIs:** nur Log-/Skriptstände, kein Live-Zähler.
