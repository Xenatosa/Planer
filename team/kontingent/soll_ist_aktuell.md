# Kontingent Soll/Ist – aktueller Stand

**Stand:** Mo 14.12.2026 20:10 Europe/Berlin · Epochen Kontingent (Vollmessung 20 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus seit Reset Do 10.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 10.12. 09:43 → Do 17.12. 09:43 | 106,4 h | 168 h | 70 % (Obergrenze, Tag 5) | 45,7 % | −24,3 Pp | 61,6 h |
| Codex 5-h-Fenster | – | – | 5 h | – | aktuell nicht messbar (letzter Eintrag 16:02: 19,0 %, Fenster endete 17:45) | – | – |
| Codex Woche | Sa 12.12. 14:50 → Sa 19.12. 14:50 | 53,3 h | 168 h | 31,7 % (linear) | 7,0 % (letzter Eintrag 16:02) | −24,7 Pp | 114,7 h |
| agy Woche (Gemini 4 Hydrogen) | Mo 14.12. 12:49 → Mo 21.12. 12:49 | 7,3 h | 168 h | 4,4 % (linear) | 0 % | −4,4 Pp | 160,7 h |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 32,6 % (14.12.).
- Tagesverbrauch: 45,7 % − 32,6 % = **13,1 Pp von 14 Pp** → **im Tagesbudget**, noch 0,9 Pp bis zur Grenze. Kein Sparbetrieb (Grenze 14 Pp nicht erreicht).
- Stundenwert 19:38: 45,7 % → seitdem +0,0 Pp in ca. 32 min.
- Tempo seit Vollmessung 16:02 (45,6 %) → 20:10 (45,7 %): +0,1 Pp in 4,1 h ≈ **0,02 Pp/h**.
- Hochrechnung Tagesbudget 14 Pp (Rest 0,9 Pp): beim Tempo seit 16:02 (≈ 0,02 Pp/h) heute nicht erreicht; seit 19:38 kein weiterer Verbrauch.
- Hochrechnung 75 % (Rest 29,3 Pp): beim Tempo seit 16:02 nicht vor dem Reset Do 17.12. 09:43 erreichbar. Nach So 22:00 gilt ohnehin die Obergrenze 100 %.
- Hochrechnung 50 % (Regel 6, Rest 4,3 Pp): beim Tempo seit 16:02 nicht vor Samstag erreichbar. Noch nicht erreicht.

## Bewertung
- **Grok-Plan:** 45,7 % ≤ Obergrenze 70 % → **im Rahmen**, Abstand −24,3 Pp.
- Tagesbudget: 13,1 von 14 Pp verbraucht, 0,9 Pp Rest; Verbrauch seit 16:02 praktisch still (+0,1 Pp).
- Aufteilung nach Bot diese Woche: Epochen Kritiker 22 %, Epochen Arbeitsliste 22 %, New Bot 13 %, Epochen Game Designer 12 %, Epochen Aufseher 7 %, übrige Bots 24 %.
- Routinen: „Kontingent-Messung 4x täglich“ 2 % (≈ 28 Läufe/Woche laut Bericht), „Araor online für Freitag-APK“ 2 % (≈ 112/Woche), „Grok-Verbrauch stündlich prüfen“ 2 % (≈ 238/Woche), „Archiv-Runde team (alle 6 h)“ 1 % (≈ 21/Woche), „Unabhängige Kontingent-Kontrolle“ 1 % (≈ 21/Woche); übrige Routinen 1 %; nicht aus Routinen 91 %.
- Aufteilung nach Tag (UTC): Do 10.12. 67 %, Fr 11.12. 2 %, Sa 12.12. 1 %, So 13.12. 1 %, Mo 14.12. 29 %.
- Regel 6 (≥ 50 % vor Samstag oder ≥ 90 % insgesamt): nicht erreicht (45,7 %).
- Regel 3: keine laufenden `codex exec`-Prozesse → kein Verstoß (Grenze 3, nur 07–22 Uhr). Messung um 20:10, innerhalb 07–22 Uhr.
- Regel 5 Archiv: „Archiv-Runde team (alle 6 h)“ mit 1 % und ca. 21 Läufen/Woche. Ein 6-h-Takt sind ca. 28 Läufe/Woche. Nicht deutlich häufiger → kein Verstoß feststellbar.
- **Codex 5-h-Fenster:** aktueller Stand nicht messbar. Neuester `rate_limits`-Eintrag ist von 16:02 (19,0 %, Fenster-Reset 17:45); seitdem wurde keine Codex-Sitzung geschrieben. Keine laufenden Codex-Prozesse. Eine Drohung, dass das Fenster voll läuft, ist aus dem alten Eintrag nicht belegbar.
- **Codex Woche:** letzter Stand 7,0 % (16:02), unter linear 31,7 %. Reset Sa 19.12. 14:50.
- **agy:** 0 % verbraucht (100 % übrig), Reset Mo 21.12. 12:49.

## Nicht messbar
- **Codex 5-h-Fenster (aktuell):** letzter Eintrag vor dem Fenster-Reset 17:45. Fehlt: ein Codex-Lauf nach 17:45 mit `rate_limits`-Eintrag.
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **Nano Banana:** nur Skript-Schätzung (28,13 $ gesamt, unverändert). Fehlt: Stand des Prepaid-Guthabens beim Anbieter.
- **ElevenLabs:** kein Live-Zähler. Letzter Log-Stand in `team/sound/kosten_log.md` (14.12. 12:52): 9.488 / 263.515 Credits. Fehlt: aktueller Abo-/Zeichenzähler aus dem ElevenLabs-Konto.
