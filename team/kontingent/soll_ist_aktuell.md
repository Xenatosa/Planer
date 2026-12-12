# Kontingent Soll/Ist – aktueller Stand

**Stand:** Sa 12.12.2026 16:02 Europe/Berlin · Epochen Kontingent (Vollmessung 16 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus seit Reset Do 10.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 10.12. 09:43 → Do 17.12. 09:43 | 54,32 h | 168 h | 42 % (Obergrenze, Tag 3) | 31,6 % | −10,4 Pp | 113,7 h |
| Codex 5-h-Fenster | seit Reset Do 10.12. 15:35 | – | 5 h | – | nicht messbar (letzter Eintrag 10.12. 13:26: 25,0 %, vor dem Reset) | – | – |
| Codex Woche | Do 10.12. 10:35 → Do 17.12. 10:35 | 53,45 h | 168 h | 31,8 % (linear) | 4,0 % (letzter Eintrag 10.12. 13:26) | −27,8 Pp | 114,5 h |
| agy Woche (Gemini 4 Hydrogen) | Mo 07.12. 12:49 → Mo 14.12. 12:49 | 123,22 h | 168 h | 73,3 % (linear) | 99,5 % | +26,2 Pp | 44,8 h |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 31,2 % (12.12.).
- Tagesverbrauch: 31,6 − 31,2 = **0,4 Pp** von 14 Pp → **im Tagesbudget**. Kein Sparbetrieb. Stundenwert 15:41: 31,6 % → seitdem +0,0 Pp.
- Tempo: 12:08 (31,5 %) → 16:02 (31,6 %): +0,1 Pp in 3,90 h ≈ **0,03 Pp/h**. Seit Tagesstart 00:16: +0,4 Pp in 15,8 h ≈ **0,03 Pp/h**.
- Hochrechnung Tagesbudget 14 Pp: beim Tempo von 0,03 Pp/h heute nicht erreichbar (Rest bis 14 Pp: 13,6 Pp ≈ 19 Tage).
- Hochrechnung 75 %: beim gleichen Tempo erst nach dem Wochen-Reset Do 17.12. 09:43 (Rest 43,4 Pp).

## Bewertung
- **Grok-Plan:** 31,6 % ≤ Obergrenze 42 % → **im Rahmen**, Abstand −10,4 Pp.
- Aufteilung nach Bot diese Woche: Epochen Arbeitsliste 25 %, Epochen Kritiker 20 %, Epochen Game Designer 16 %, Epochen Aufseher 9 %, New Bot 6 %, übrige Bots 24 %.
- Routinen: „Grok-Verbrauch stündlich prüfen“ 2 % (≈ 238 Läufe/Woche laut Bericht), „Kontingent-Messung 4x täglich“ 2 % (≈ 28/Woche), „Araor online für Freitag-APK“ 1 % (≈ 112/Woche), „Unabhängige Kontingent-Kontrolle“ 1 % (≈ 21/Woche), „Archiv-Runde team (alle 6 h)“ 1 % (≈ 21/Woche); übrige Routinen ≈ 1 %; nicht aus Routinen 92 %.
- Regel 6 (≥ 90 % insgesamt): nicht erreicht (31,6 %).
- Regel 3: keine laufenden `codex`-Prozesse → kein Verstoß (Grenze 3, nur 07–22 Uhr). Messung um 16:02, innerhalb 07–22 Uhr.
- Regel 5 Archiv: „Archiv-Runde team (alle 6 h)“ mit 1 % und ca. 21 Läufen/Woche. Ein 6-h-Takt sind ca. 28 Läufe/Woche. Nicht deutlich häufiger → kein Verstoß feststellbar.
- **Codex 5-h-Fenster:** aktueller Stand nicht messbar. Letzter Eintrag 10.12. 13:26 zeigte 25 %; das Fenster wurde um 15:35 zurückgesetzt, danach gibt es keinen `rate_limits`-Eintrag und keine laufenden Codex-Prozesse. Eine Drohung, dass das Fenster voll läuft, ist nicht feststellbar.
- **Codex Woche:** 4,0 % (letzter Eintrag 10.12. 13:26), unter linear 31,8 %.
- **agy:** 99,5 % verbraucht (0,5 % übrig), Reset Mo 14.12. 12:49.

## Nicht messbar
- **Codex 5-h-Fenster (aktuell):** kein `rate_limits`-Eintrag nach dem Fenster-Reset 10.12. 15:35. Fehlt: ein Codex-Lauf, der einen neuen Eintrag schreibt.
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **Nano Banana:** nur Skript-Schätzung (28,13 $ gesamt, unverändert). Fehlt: Stand des Prepaid-Guthabens beim Anbieter.
- **ElevenLabs:** kein Live-Zähler. Letzter Log-Stand in `team/sound/kosten_log.md` (10.12.): 2.888 / 263.515 Credits. Fehlt: aktueller Abo-/Zeichenzähler aus dem ElevenLabs-Konto.
