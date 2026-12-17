# Kontingent Soll/Ist – aktueller Stand

**Stand:** Do 17.12.2026 12:06 Europe/Berlin · Epochen Kontingent (Vollmessung 12 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus neu seit Reset Do 17.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 17.12. 09:43 → Do 24.12. 09:43 | 2,4 h | 168 h | 14 % (Obergrenze, 1. Kalendertag) | 6,3 % | −7,7 Pp | 165,6 h |
| Codex 5-h-Fenster | bis Do 17.12. 13:08 | ca. 4,0 h | 5 h | – | 69,0 % | – | 1,0 h |
| Codex Woche | Mi 16.12. 07:00 → Mi 23.12. 07:00 | 29,1 h | 168 h | 17,3 % (linear) | 15,0 % | −2,3 Pp | 138,9 h |
| agy Woche (Gemini 4 Hydrogen) | angezeigter Reset Do 24.12. 12:05, wandert mit der Abfrage | nicht bestimmbar | 168 h | nicht bestimmbar | 0 % | – | angezeigt ca. 7 Tage |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 0,0 % (17.12., Datei 10:10, nach dem Wochen-Reset 09:43).
- Tagesverbrauch: 6,3 % − 0,0 % = **6,3 Pp von 14 Pp** → **im Tagesbudget**, noch 7,7 Pp bis zur Grenze. Kein Sparbetrieb.
- Stundenwert 11:40: 5,6 % → bis 12:06 +0,7 Pp in ca. 0,43 h ≈ **1,6 Pp/h**.
- Seit Reset 09:43 (0 %) → 12:06 (6,3 %): +6,3 Pp in ca. 2,4 h ≈ **2,6 Pp/h**.
- **Hochrechnung Tagesbudget 14 Pp** (Rest 7,7 Pp): bei ca. 2,6 Pp/h etwa **15:00**, beim Tempo seit 11:40 (ca. 1,6 Pp/h) etwa **16:50**. Danach Sparbetrieb bis Fr 18.12. 07:00.
- Hochrechnung 75 % (Rest 68,7 Pp): beim aktuellen Tempo frühestens Fr 18.12. nachmittags, nicht nah.
- Regel 6: 50 % vor Samstag 00:00 nicht erreicht (6,3 %). 90 % nicht erreicht.

## Bewertung
- **Grok-Plan:** 6,3 % ≤ Obergrenze 14 % → **im Rahmen**, Abstand −7,7 Pp.
- **Warnung:** Das Tagesbudget von 14 Pp könnte heute Nachmittag (ca. 15:00–16:50) erreicht werden, wenn das Tempo so bleibt.
- Aufteilung nach Bot diese Woche (Anteile am Grok-Bot-Verbrauch): New Bot 43 %, Epochen Game Designer 28 %, Epochen Kritiker 12 %, Epochen Kontingent 9 %, Epochen Aufseher 2 %, übrige Bots 6 %. Größte Verbraucher: New Bot, Epochen Game Designer, Epochen Kritiker.
- Routinen: „Grok-Verbrauch stündlich prüfen“ 7 %, „Kontingent-Messung 4x täglich“ < 1 %, nicht aus Routinen 93 %.
- Regel 3: 3 laufende Codex-Jobs (skins_dorfkarte/j21b seit 11:26, GDD v180_phase2 seit 11:57, original_abgleich/jF2 resume seit 12:05), Messung 12:06 innerhalb 07–22 Uhr → an der Grenze von 3, kein Verstoß. Wer welchen Job gestartet hat, ist aus den Prozessen nicht ablesbar.
- Regel 5 Archiv: „Archiv-Runde team (alle 6 h)“ erscheint in der Aufteilung nach Routine dieser Woche nicht → nicht feststellbar, kein Verstoß erkennbar.
- **Codex 5-h-Fenster:** 69,0 %, Reset 13:08. Tempo ≈ 13,8 Pp/h (letzte ca. 1,1 h) bis ≈ 17,4 Pp/h (seit Fensterbeginn). Hochrechnung zum Reset ca. 83–87 % → **droht nicht vollzulaufen**.
- **Codex Woche:** 15,0 %, 2,3 Pp unter linear 17,3 %. Reset Mi 23.12. 07:00.
- **agy:** 0 % verbraucht (100 % übrig). Angezeigter Reset Do 24.12. 12:05; wandert mit der Abfrage, daher kein festes lineares Soll.

## Nicht messbar
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **agy lineares Soll:** angezeigter Reset wandert mit der Abfrage, solange nichts verbraucht ist. Fehlt: ein fester Zyklusbeginn.
- **Archiv-Takt:** Archiv-Routine in der Aufteilung dieser Woche nicht aufgeführt. Fehlt: Laufzahl der Archiv-Routine.
- **Bezahlte APIs:** nur Log-/Skriptstände, kein Live-Zähler.
