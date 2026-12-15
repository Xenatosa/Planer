# Kontingent Soll/Ist – aktueller Stand

**Stand:** Di 15.12.2026 20:01 Europe/Berlin · Epochen Kontingent (Vollmessung 20 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus seit Reset Do 10.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 10.12. 09:43 → Do 17.12. 09:43 | 130,3 h | 168 h | 84 % (Obergrenze, Tag 6) | 50,2 % | −33,8 Pp | 37,7 h |
| Codex 5-h-Fenster | vorheriges Fenster bis Di 15.12. 12:03 | – | 5 h | – | nicht messbar nach Reset 12:03 (letzter Eintrag 10:49: 14,0 %) | – | vorheriges Fenster um 12:03 zurückgesetzt |
| Codex Woche | Sa 12.12. 14:50 → Sa 19.12. 14:50 | 77,2 h | 168 h | 45,9 % (linear) | 9,0 % (Eintrag 10:49) | −36,9 Pp | 90,8 h |
| agy Woche (Gemini 4 Hydrogen) | angezeigter Reset Di 22.12. 20:00, wandert mit der Abfrage | nicht bestimmbar | 168 h | nicht bestimmbar | 0 % | – | angezeigt ca. 7 Tage |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 45,8 % (15.12.).
- Tagesverbrauch: 50,2 % − 45,8 % = **4,4 Pp von 14 Pp** → **im Tagesbudget**, noch 9,6 Pp bis zur Grenze. Kein Sparbetrieb.
- Stundenwert 19:37: 50,2 % → bis 20:01 unverändert.
- Tempo seit 16:04 (50,1 %) → 20:01 (50,2 %): +0,1 Pp in ca. 4,0 h ≈ **0,03 Pp/h**.
- Tempo seit Tagesstart 00:07 (45,8 %) → 20:01 (50,2 %): +4,4 Pp in ca. 19,9 h ≈ **0,22 Pp/h**.
- Hochrechnung Tagesbudget 14 Pp (Rest 9,6 Pp): bei beiden Tempi nicht heute erreichbar (frühestens in ca. 43 h).
- Hochrechnung 75 % (Rest 24,8 Pp): beim Tempo seit Tagesstart in ca. 112 h, nach dem Reset Do 17.12. 09:43; beim Tempo seit 16:04 ebenfalls nicht vor dem Reset.
- Regel 6: **50 % erreicht** am Di 15.12. (seit 12:07), also vor Samstag 00:00. Stand jetzt 50,2 %.

## Bewertung
- **Grok-Plan:** 50,2 % ≤ Obergrenze 84 % → **im Rahmen**, Abstand −33,8 Pp.
- Tagesbudget: 4,4 von 14 Pp verbraucht.
- Aufteilung nach Bot diese Woche: Epochen Kritiker 22 %, Epochen Arbeitsliste 20 %, New Bot 17 %, Epochen Game Designer 11 %, Epochen Aufseher 7 %, Epochen Sound 6 %, übrige Bots 17 %.
- Routinen: „Kontingent-Messung 4x täglich“ 3 % (≈ 28 Läufe/Woche), „Grok-Verbrauch stündlich prüfen“ 2 % (≈ 238/Woche), „New Bot: Araor online für Freitag-APK“ 1 % (≈ 112/Woche), „Archiv-Runde team (alle 6 h)“ 1 % (≈ 21/Woche), „Unabhängige Kontingent-Kontrolle“ 1 % (≈ 21/Woche).
- Regel 3: kein laufender `codex exec`-Job → kein Verstoß (Grenze 3, nur 07–22 Uhr). Messung um 20:01, innerhalb 07–22 Uhr.
- Regel 5 Archiv: „Archiv-Runde team (alle 6 h)“ mit 1 % und ca. 21 Läufen/Woche. Ein 6-h-Takt sind ca. 28 Läufe/Woche. Nicht deutlich häufiger → kein Verstoß feststellbar.
- **Codex 5-h-Fenster:** letzter Eintrag 10:49 zeigte 14,0 % im Fenster, das um 12:03 zurückgesetzt wurde. Seit dem Reset keine Codex-Sitzung, daher aktueller Stand nicht messbar. Keine Drohung erkennbar, weil seitdem kein Codex-Lauf stattfand.
- **Codex Woche:** 9,0 % laut Eintrag 10:49, unter linear 45,9 %. Reset Sa 19.12. 14:50. Codex-Kontingent bleibt weitgehend ungenutzt.
- **agy:** 0 % verbraucht (100 % übrig). Angezeigter Reset Di 22.12. 20:00; der Zeitpunkt liegt etwa 7 Tage nach der Abfrage, daher kein festes lineares Soll.

## Nicht messbar
- **Codex 5-h-Fenster nach Reset 12:03:** kein `rate_limits`-Eintrag nach dem Reset. Fehlt: eine Codex-Sitzung nach 12:03.
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **agy lineares Soll:** angezeigter Reset wandert mit der Abfrage, solange nichts verbraucht ist. Fehlt: ein fester Zyklusbeginn.
- **Bezahlte APIs:** nur Log-/Skriptstände, kein Live-Zähler.
