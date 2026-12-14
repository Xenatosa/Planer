# Kontingent Soll/Ist – aktueller Stand

**Stand:** Mo 14.12.2026 16:02 Europe/Berlin · Epochen Kontingent (Vollmessung 16 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus seit Reset Do 10.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 10.12. 09:43 → Do 17.12. 09:43 | 102,3 h | 168 h | 70 % (Obergrenze, Tag 5) | 45,6 % | −24,4 Pp | 65,7 h |
| Codex 5-h-Fenster | Mo 14.12. 12:45 → Mo 14.12. 17:45 | 3,3 h | 5 h | – | 19,0 % | – | 1,7 h |
| Codex Woche | Sa 12.12. 14:50 → Sa 19.12. 14:50 | 49,2 h | 168 h | 29,3 % (linear) | 7,0 % | −22,3 Pp | 118,8 h |
| agy Woche (Gemini 4 Hydrogen) | Mo 14.12. 12:49 → Mo 21.12. 12:49 | 3,2 h | 168 h | 1,9 % (linear) | 0 % | −1,9 Pp | 164,8 h |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 32,6 % (14.12.).
- Tagesverbrauch: 45,6 % − 32,6 % = **13,0 Pp von 14 Pp** → **im Tagesbudget**, aber nur noch 1,0 Pp bis zur Grenze. Kein Sparbetrieb (Grenze 14 Pp nicht erreicht).
- Stundenwert 15:43: 45,6 % → seitdem +0,0 Pp in ca. 19 min. Zuletzt kein weiterer Verbrauch.
- Tempo seit Vollmessung 12:06 (39,3 %) → 16:02 (45,6 %): +6,3 Pp in 3,9 h ≈ **1,6 Pp/h**.
- Hochrechnung Tagesbudget 14 Pp (Rest 1,0 Pp): beim Tempo seit 12:06 (≈ 1,6 Pp/h) gegen **16:40** heute; beim Tempo seit 15:43 (0 Pp/h) wird es heute nicht erreicht.
- Hochrechnung 75 % (Rest 29,4 Pp): beim Tempo seit 12:06 gegen **Di 15.12. ca. 10:23**. 75 % ist die Grenze bis So 22:00; danach gilt bis zum Reset Do 17.12. 09:43 die Obergrenze 100 %.
- Hochrechnung 50 % (Regel 6, Rest 4,4 Pp): beim Tempo seit 12:06 gegen **heute ca. 18:47**. Noch nicht erreicht.

## Bewertung
- **Grok-Plan:** 45,6 % ≤ Obergrenze 70 % → **im Rahmen**, Abstand −24,4 Pp.
- **Warnung Tagesbudget:** 13,0 von 14 Pp verbraucht. Bei anhaltendem Tempo seit 12:06 wäre das Tagesbudget gegen 16:40 erreicht; seit 15:43 ist der Stand unverändert.
- Aufteilung nach Bot diese Woche: Epochen Kritiker 22 %, Epochen Arbeitsliste 22 %, New Bot 13 %, Epochen Game Designer 12 %, Epochen Aufseher 7 %, übrige Bots 24 %.
- Routinen: „Kontingent-Messung 4x täglich“ 2 % (≈ 28 Läufe/Woche laut Bericht), „Araor online für Freitag-APK“ 2 % (≈ 112/Woche), „Grok-Verbrauch stündlich prüfen“ 2 % (≈ 238/Woche), „Archiv-Runde team (alle 6 h)“ 1 % (≈ 21/Woche), „Unabhängige Kontingent-Kontrolle“ <1 % (≈ 21/Woche); übrige Routinen 1 %; nicht aus Routinen 92 %.
- Regel 6 (≥ 50 % vor Samstag oder ≥ 90 % insgesamt): nicht erreicht (45,6 %).
- Regel 3: keine laufenden `codex exec`-Prozesse → kein Verstoß (Grenze 3, nur 07–22 Uhr). Messung um 16:02, innerhalb 07–22 Uhr.
- Regel 5 Archiv: „Archiv-Runde team (alle 6 h)“ mit 1 % und ca. 21 Läufen/Woche. Ein 6-h-Takt sind ca. 28 Läufe/Woche. Nicht deutlich häufiger → kein Verstoß feststellbar.
- **Codex 5-h-Fenster:** 19,0 % verbraucht, Reset 17:45. Keine Drohung, dass das Fenster vor dem Reset voll läuft (81 Pp frei, keine laufenden Codex-Jobs).
- **Codex Woche:** 7,0 %, unter linear 29,3 %. Reset Sa 19.12. 14:50.
- **agy:** 0 % verbraucht (100 % übrig), neuer Zyklus, Reset Mo 21.12. 12:49.

## Nicht messbar
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **Nano Banana:** nur Skript-Schätzung (28,13 $ gesamt, unverändert). Fehlt: Stand des Prepaid-Guthabens beim Anbieter.
- **ElevenLabs:** kein Live-Zähler. Letzter Log-Stand in `team/sound/kosten_log.md` (14.12. 12:52): 9.488 / 263.515 Credits. Fehlt: aktueller Abo-/Zeichenzähler aus dem ElevenLabs-Konto.
