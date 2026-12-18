# Kontingent Soll/Ist – aktueller Stand

**Stand:** Fr 18.12.2026 08:07 Europe/Berlin · Epochen Kontingent (Vollmessung 8 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus seit Reset Do 17.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 17.12. 09:43 → Do 24.12. 09:43 | 22,4 h | 168 h | 28 % (Obergrenze, 2. Kalendertag) | 12,6 % | −15,4 Pp | 145,6 h |
| Codex 5-h-Fenster | aktuelles Fenster ohne Eintrag | – | 5 h | – | nicht messbar | – | – |
| Codex Woche | Mi 16.12. 07:00 → Mi 23.12. 07:00 | 49,1 h | 168 h | 29,2 % (linear) | 23,0 % (Eintrag 17.12. 21:31) | −6,2 Pp | 118,9 h |
| agy Woche (Gemini 4 Hydrogen) | angezeigter Reset Fr 25.12. 08:06, wandert mit der Abfrage | nicht bestimmbar | 168 h | nicht bestimmbar | 0 % | – | angezeigt ca. 7 Tage |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 12,2 % (18.12.).
- Tagesverbrauch: 12,6 % − 12,2 % = **0,4 Pp von 14 Pp** → **im Tagesbudget**, noch 13,6 Pp bis zur Grenze. Kein Sparbetrieb.
- Vollmessung 17.12. 20:04: 11,1 % → bis 08:07 +1,5 Pp in ca. 12,1 h ≈ **0,1 Pp/h**.
- Stundenwert 07:17: 12,4 % → bis 08:07 +0,2 Pp in ca. 0,8 h ≈ **0,2 Pp/h**.
- Seit Reset 09:43 (0 %) → 08:07 (12,6 %): +12,6 Pp in ca. 22,4 h ≈ **0,6 Pp/h**.
- **Hochrechnung Tagesbudget 14 Pp** (Rest 13,6 Pp): bei keinem der gemessenen Tempi heute erreicht.
- Hochrechnung 75 % (Rest 62,4 Pp): beim Tempo seit Reset nicht vor So 20.12. 22:00, nicht nah.
- Regel 6: 50 % vor Samstag 00:00 nicht erreicht (12,6 %). 90 % nicht erreicht.

## Bewertung
- **Grok-Plan:** 12,6 % ≤ Obergrenze 28 % → **im Rahmen**, Abstand −15,4 Pp.
- Aufteilung nach Bot diese Woche (Anteile am Grok-Bot-Verbrauch): New Bot 34 %, Epochen Game Designer 32 %, Epochen Kritiker 13 %, Epochen Kontingent 12 %, Epochen Archiv 3 %, übrige Bots 6 %. Größte Verbraucher: New Bot, Epochen Game Designer, Epochen Kritiker.
- Routinen: „Grok-Verbrauch stündlich prüfen“ 8 % (ca. 119 Läufe/Woche), „Archiv-Runde team (alle 6 h)“ 3 % (ca. 21 Läufe/Woche), „Kontingent-Messung 4x täglich“ 2 % (ca. 28), „Täglicher Arbeitslisten-Abgleich“ 1 % (ca. 7), „Original-Abgleich weiter anstoßen“ 1 % (ca. 49). Nicht aus Routinen: 84 %.
- Regel 3: 0 laufende codex-exec-Prozesse, Messung 08:07 innerhalb 07–22 Uhr → kein Verstoß.
- Regel 5 Archiv: ca. 21 Läufe/Woche laut Aufteilung, 6-h-Takt wären 28/Woche → nicht deutlich häufiger, kein Verstoß erkennbar.
- **Codex 5-h-Fenster:** aktueller Stand nicht messbar. Letzter `rate_limits`-Eintrag 17.12. 21:31: 11,0 %, Fenster-Reset 17.12. 23:14 (abgelaufen). Seitdem keine neuere Codex-Sitzung. Fehlt: ein Codex-Lauf nach dem Fenster-Reset, der einen neuen Eintrag schreibt. Kein Hinweis, dass das Fenster vollläuft.
- **Codex Woche:** letzter gemessener Stand 23,0 % (17.12. 21:31), 6,2 Pp unter linear 29,2 %. Reset Mi 23.12. 07:00.
- **agy:** 0 % verbraucht (100 % übrig). Angezeigter Reset Fr 25.12. 08:06; wandert mit der Abfrage, daher kein festes lineares Soll.

## Nicht messbar
- **Codex 5-h-Fenster aktuell:** neuester Eintrag gehört zu einem bereits abgelaufenen Fenster. Fehlt: ein neuer `rate_limits`-Eintrag.
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **agy lineares Soll:** angezeigter Reset wandert mit der Abfrage, solange nichts verbraucht ist. Fehlt: ein fester Zyklusbeginn.
- **Bezahlte APIs:** nur Log-/Skriptstände, kein Live-Zähler.
