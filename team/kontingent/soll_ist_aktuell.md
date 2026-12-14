# Kontingent Soll/Ist – aktueller Stand

**Stand:** Mo 14.12.2026 12:06 Europe/Berlin · Epochen Kontingent (Vollmessung 12 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus seit Reset Do 10.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 10.12. 09:43 → Do 17.12. 09:43 | 98,4 h | 168 h | 70 % (Obergrenze, Tag 5) | 39,3 % | −30,7 Pp | 69,6 h |
| Codex 5-h-Fenster | Mo 14.12. 07:44 → Mo 14.12. 12:44 | 4,35 h | 5 h | – | 17,0 % | – | 0,65 h |
| Codex Woche | Sa 12.12. 14:50 → Sa 19.12. 14:50 | 45,3 h | 168 h | 26,9 % (linear) | 3,0 % | −23,9 Pp | 122,7 h |
| agy Woche (Gemini 4 Hydrogen) | Mo 07.12. 12:49 → Mo 14.12. 12:49 | 167,3 h | 168 h | 99,6 % (linear) | 99,5 % | −0,1 Pp | 0,7 h |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 32,6 % (14.12.).
- Tagesverbrauch: 39,3 % − 32,6 % = **6,7 Pp von 14 Pp** → **im Tagesbudget**. Kein Sparbetrieb.
- Stundenwert 11:44: 37,0 % → seitdem +2,3 Pp in ca. 22 min ≈ **6,3 Pp/h** (kurzes Tempo).
- Tempo seit Vollmessung 08:10 (33 %, nur ganze Prozent) → 12:05 (39,3 %): etwa +6,3 Pp in 3,9 h ≈ **1,6 Pp/h**.
- Hochrechnung Tagesbudget 14 Pp: beim kurzen Tempo seit 11:44 (≈ 6,3 Pp/h, Rest 7,3 Pp) gegen **13:14**; beim Tempo seit 08:10 (≈ 1,6 Pp/h) gegen **16:38** heute.
- Hochrechnung 75 %: beim kurzen Tempo gegen heute ca. 17:43; beim Tempo seit 08:10 gegen Di 15.12. ca. 10:21. Beides vor dem Wochen-Reset Do 17.12. 09:43, falls das Tempo anhält. 75 % ist die Grenze bis So 22:00; danach gilt bis zum Reset 100 %.

## Bewertung
- **Grok-Plan:** 39,3 % ≤ Obergrenze 70 % → **im Rahmen**, Abstand −30,7 Pp.
- Aufteilung nach Bot diese Woche: Epochen Arbeitsliste 25 %, Epochen Kritiker 19 %, Epochen Game Designer 14 %, New Bot 9 %, Epochen Aufseher 9 %, übrige Bots 24 %.
- Routinen: „Kontingent-Messung 4x täglich“ 2 % (≈ 28 Läufe/Woche laut Bericht), „Araor online für Freitag-APK“ 2 % (≈ 112/Woche), „Grok-Verbrauch stündlich prüfen“ 2 % (≈ 238/Woche), „Archiv-Runde team (alle 6 h)“ 1 % (≈ 21/Woche), „Unabhängige Kontingent-Kontrolle“ 1 % (≈ 21/Woche); übrige Routinen 1 %; nicht aus Routinen 91 %.
- Regel 6 (≥ 50 % vor Samstag oder ≥ 90 % insgesamt): nicht erreicht (39,3 %).
- Regel 3: 1 laufender `codex exec`-Job (Kritik Dorf Elv/slw, seit 11:58) → kein Verstoß (Grenze 3, nur 07–22 Uhr). Messung um 12:05, innerhalb 07–22 Uhr.
- Regel 5 Archiv: „Archiv-Runde team (alle 6 h)“ mit 1 % und ca. 21 Läufen/Woche. Ein 6-h-Takt sind ca. 28 Läufe/Woche. Nicht deutlich häufiger → kein Verstoß feststellbar.
- **Codex 5-h-Fenster:** 17,0 % verbraucht, Reset 12:44. Keine Drohung, dass das Fenster vor dem Reset voll läuft.
- **Codex Woche:** 3,0 %, unter linear 26,9 %. Reset Sa 19.12. 14:50.
- **agy:** 99,5 % verbraucht (0,5 % übrig), Reset Mo 14.12. 12:49.
- Warnung: Tagesverbrauch noch unter 14 Pp, aber das Tempo seit 11:44 ist hoch. Wenn es so bleibt, wäre das Tagesbudget gegen 13:14 erreicht.

## Nicht messbar
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **Nano Banana:** nur Skript-Schätzung (28,13 $ gesamt, unverändert). Fehlt: Stand des Prepaid-Guthabens beim Anbieter.
- **ElevenLabs:** kein Live-Zähler. Letzter Log-Stand in `team/sound/kosten_log.md` (14.12. 11:47): 6.188 / 263.515 Credits. Fehlt: aktueller Abo-/Zeichenzähler aus dem ElevenLabs-Konto.
