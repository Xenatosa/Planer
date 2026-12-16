# Kontingent Soll/Ist – aktueller Stand

**Stand:** Mi 16.12.2026 08:04 Europe/Berlin · Epochen Kontingent (Vollmessung 8 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus seit Reset Do 10.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 10.12. 09:43 → Do 17.12. 09:43 | 142,4 h | 168 h | 98 % (Obergrenze, Tag 7) | 52,2 % | −45,8 Pp | 25,7 h |
| Codex 5-h-Fenster | Mi 16.12. 07:00 → Mi 16.12. 12:00 | 1,1 h | 5 h | – | 1,0 % (Eintrag 08:03) | – | 3,9 h |
| Codex Woche | Mi 16.12. 07:00 → Mi 23.12. 07:00 | 1,1 h | 168 h | 0,6 % (linear) | 0,0 % (Eintrag 08:03) | −0,6 Pp | 166,9 h |
| agy Woche (Gemini 4 Hydrogen) | angezeigter Reset Mi 23.12. 08:03, wandert mit der Abfrage | nicht bestimmbar | 168 h | nicht bestimmbar | 0 % | – | angezeigt ca. 7 Tage |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 50,2 % (16.12., Datei 00:16).
- Tagesverbrauch: 52,2 % − 50,2 % = **2,0 Pp von 14 Pp** → **im Tagesbudget**, noch 12,0 Pp bis zur Grenze. Kein Sparbetrieb.
- Stundenwert 07:38: 52,1 % → bis 08:04 +0,1 Pp in ca. 0,4 h ≈ **0,23 Pp/h**.
- Tempo seit Tagesstart 00:16 (50,2 %) → 08:04 (52,2 %): +2,0 Pp in ca. 7,8 h ≈ **0,26 Pp/h**.
- Hochrechnung Tagesbudget 14 Pp (Rest 12,0 Pp): bei ca. 0,26 Pp/h in ca. 46 h, nicht heute.
- Hochrechnung 75 % (Rest 22,8 Pp): bei ca. 0,26 Pp/h in ca. 88 h, nach dem Reset Do 17.12. 09:43.
- Regel 6: 50 % bereits am Di 15.12. erreicht (vor Samstag 00:00), Stand jetzt 52,2 %. 90 % nicht erreicht.

## Bewertung
- **Grok-Plan:** 52,2 % ≤ Obergrenze 98 % → **im Rahmen**, Abstand −45,8 Pp.
- Tagesbudget: 2,0 von 14 Pp verbraucht.
- Aufteilung nach Bot diese Woche: Epochen Kritiker 21 %, New Bot 20 %, Epochen Arbeitsliste 19 %, Epochen Game Designer 10 %, Epochen Aufseher 7 %, übrige Bots 23 %.
- Routinen: „Kontingent-Messung 4x täglich“ 3 % (≈ 28 Läufe/Woche), „Grok-Verbrauch stündlich prüfen“ 2 % (≈ 238/Woche), „Araor online für Freitag-APK“ 1 % (≈ 112/Woche), „Archiv-Runde team (alle 6 h)“ 1 % (≈ 21/Woche), „Unabhängige Kontingent-Kontrolle“ 1 % (≈ 21/Woche).
- Regel 3: 1 laufender `codex exec`-Job (skins_dorfkarte/j18, seit 07:15) → kein Verstoß (Grenze 3, nur 07–22 Uhr). Messung um 08:04, innerhalb 07–22 Uhr.
- Regel 5 Archiv: „Archiv-Runde team (alle 6 h)“ mit 1 % und ca. 21 Läufen/Woche. Ein 6-h-Takt sind ca. 28 Läufe/Woche. Nicht deutlich häufiger → kein Verstoß feststellbar.
- **Codex 5-h-Fenster:** 1,0 % laut Eintrag 08:03, Reset 12:00. Kein Drohen, vor dem Reset vollzulaufen.
- **Codex Woche:** 0,0 % laut Eintrag 08:03, unter linear 0,6 %. Neuer Zyklus, Reset Mi 23.12. 07:00 (vorheriger Reset war Sa 19.12. 14:50).
- **agy:** 0 % verbraucht (100 % übrig). Angezeigter Reset Mi 23.12. 08:03; der Zeitpunkt liegt etwa 7 Tage nach der Abfrage, daher kein festes lineares Soll.

## Nicht messbar
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **agy lineares Soll:** angezeigter Reset wandert mit der Abfrage, solange nichts verbraucht ist. Fehlt: ein fester Zyklusbeginn.
- **Bezahlte APIs:** nur Log-/Skriptstände, kein Live-Zähler.
