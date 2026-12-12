# Kontingent Soll/Ist – aktueller Stand

**Stand:** Sa 12.12.2026 08:04 Europe/Berlin · Epochen Kontingent (Vollmessung 8 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus seit Reset Do 10.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 10.12. 09:43 → Do 17.12. 09:43 | 46,35 h | 168 h | 42 % (Obergrenze, Tag 3) | 31,3 % | −10,7 Pp | 121,7 h |
| Codex 5-h-Fenster | seit Reset Do 10.12. 15:35 | – | 5 h | – | nicht messbar (letzter Eintrag 10.12. 13:26: 25,0 %, vor dem Reset) | – | – |
| Codex Woche | Do 10.12. 10:35 → Do 17.12. 10:35 | 45,48 h | 168 h | 27,1 % (linear) | 4,0 % (letzter Eintrag 10.12. 13:26) | −23,1 Pp | 122,5 h |
| agy Woche (Gemini 4 Hydrogen) | Mo 07.12. 12:49 → Mo 14.12. 12:49 | 115,25 h | 168 h | 68,6 % (linear) | 99,5 % | +30,9 Pp | 52,8 h |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 31,2 % (12.12.).
- Tagesverbrauch: 31,3 − 31,2 = **0,1 Pp** von 14 Pp → **im Tagesbudget**. Kein Sparbetrieb. Stundenwert 07:43: 31,3 %.
- Tempo: 11.12. 20:04 (31,2 %) → 12.12. 08:04 (31,3 %): +0,1 Pp in 12,0 h ≈ **0,01 Pp/h**. Seit Tagesstart 00:16: +0,1 Pp in 7,8 h ≈ **0,01 Pp/h**.
- Hochrechnung Tagesbudget 14 Pp: beim Tempo von 0,01 Pp/h heute nicht erreichbar (Rest bis 14 Pp: 13,9 Pp).
- Hochrechnung 75 %: beim gleichen Tempo erst nach dem Wochen-Reset Do 17.12. 09:43.

## Bewertung
- **Grok-Plan:** 31,3 % ≤ Obergrenze 42 % → **im Rahmen**, Abstand −10,7 Pp (11.12. 20:04: 31,2 % gegen 28 %, damals Überzug +3,2 Pp; die Obergrenze ist am Samstag auf 42 % gestiegen).
- Aufteilung nach Bot diese Woche: Epochen Arbeitsliste 25 %, Epochen Kritiker 21 %, Epochen Game Designer 15 %, Epochen Aufseher 9 %, Epochen Sound 6 %, übrige Bots 24 %.
- Routinen: „Grok-Verbrauch stündlich prüfen“ 2 % (≈ 238 Läufe/Woche laut Bericht), „Kontingent-Messung 4x täglich“ 2 % (≈ 28/Woche), „Araor online für Freitag-APK“ 1 % (≈ 112/Woche), „Archiv-Runde team (alle 6 h)“ 1 % (≈ 21/Woche), „Unabhängige Kontingent-Kontrolle“ 1 % (≈ 21/Woche); übrige Routinen ≈ 1 %; nicht aus Routinen 93 %.
- Regel 6 (≥ 90 % insgesamt): nicht erreicht. (≥ 50 % vor Sa 00:00: nicht eingetreten, Stand 31,3 %.)
- Regel 3: keine laufenden `codex`-Prozesse → kein Verstoß (Grenze 3, nur 07–22 Uhr). Messung um 08:04, innerhalb 07–22 Uhr.
- Regel 5 Archiv: „Archiv-Runde team (alle 6 h)“ mit 1 % und ca. 21 Läufen/Woche. Ein 6-h-Takt sind ca. 28 Läufe/Woche. Nicht deutlich häufiger → kein Verstoß feststellbar.
- **Codex 5-h-Fenster:** aktueller Stand nicht messbar. Letzter Eintrag 10.12. 13:26 zeigte 25 %; das Fenster wurde um 15:35 zurückgesetzt, danach gibt es keinen `rate_limits`-Eintrag und keine laufenden Codex-Prozesse. Eine Drohung, dass das Fenster voll läuft, ist nicht feststellbar.
- **Codex Woche:** 4,0 % (letzter Eintrag 10.12. 13:26), unter linear 27,1 %.
- **agy:** 99,5 % verbraucht (0,5 % übrig), Reset Mo 14.12. 12:49.

## Nicht messbar
- **Codex 5-h-Fenster (aktuell):** kein `rate_limits`-Eintrag nach dem Fenster-Reset 10.12. 15:35. Fehlt: ein Codex-Lauf, der einen neuen Eintrag schreibt.
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **Nano Banana:** nur Skript-Schätzung (28,13 $ gesamt, unverändert). Fehlt: Stand des Prepaid-Guthabens beim Anbieter.
- **ElevenLabs:** kein Live-Zähler. Letzter Log-Stand in `team/sound/kosten_log.md` (10.12.): 2.888 / 263.515 Credits. Fehlt: aktueller Abo-/Zeichenzähler aus dem ElevenLabs-Konto.
