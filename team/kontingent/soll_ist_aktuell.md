# Kontingent Soll/Ist – aktueller Stand

**Stand:** Fr 11.12.2026 08:08 Europe/Berlin · Epochen Kontingent (Vollmessung 8 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Neuer Grok-Zyklus seit Reset Do 10.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 10.12. 09:43 → Do 17.12. 09:43 | 22,42 h | 168 h | 28 % (Obergrenze, Tag 2) | 30,6 % | +2,6 Pp (Überzug) | 145,6 h |
| Codex 5-h-Fenster | seit Reset Do 10.12. 15:35 | – | 5 h | – | nicht messbar (letzter Eintrag 10.12. 13:26: 25,0 %, vor dem Reset) | – | – |
| Codex Woche | Do 10.12. 10:35 → Do 17.12. 10:35 | 21,55 h | 168 h | 12,8 % (linear) | 4,0 % (letzter Eintrag 10.12. 13:26) | −8,8 Pp | 146,5 h |
| agy Woche (Gemini 4 Hydrogen) | Mo 07.12. 12:49 → Mo 14.12. 12:49 | 91,31 h | 168 h | 54,4 % (linear) | 99,5 % | +45,1 Pp | 76,7 h |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 30,5 % (11.12.).
- Tagesverbrauch: 30,6 − 30,5 = **0,1 Pp** von 14 Pp → **im Tagesbudget**. Kein Sparbetrieb.
- Tempo: 10.12. 20:09 (30,4 %) → 11.12. 08:08 (30,6 %): +0,2 Pp in 11,98 h ≈ **0,02 Pp/h**. 11.12. 00:14 (Tagesstart 30,5 %) → 08:08: +0,1 Pp in 7,90 h ≈ **0,01 Pp/h**. Stundenwert 07:39: 30,6 % → seitdem +0,0 Pp.
- Hochrechnung Tagesbudget 14 Pp: beim Tempo seit 20:09 (0,02 Pp/h) heute nicht erreichbar (Rest bis 14 Pp: 13,9 Pp).
- Hochrechnung 75 %: beim gleichen Tempo erst nach dem Wochen-Reset Do 17.12. 09:43.
- Hochrechnung 50 % (Regel 6, vor Sa 00:00): beim gleichen Tempo **nicht vor Samstag**.

## Bewertung
- **Grok-Plan:** 30,6 % > Obergrenze 28 % → **Überzug +2,6 Pp** (10.12. 20:09: +16,4 Pp gegen Obergrenze 14 %). Verursacher laut Aufteilung nach Bot diese Woche: Epochen Arbeitsliste 26 %, Epochen Kritiker 21 %, Epochen Game Designer 16 %, Epochen Aufseher 9 %, Epochen Sound 6 %, übrige Bots 22 %.
- Routinen: „Grok-Verbrauch stündlich prüfen“ 3 % (≈ 238 Läufe/Woche laut Bericht), „Kontingent-Messung 4x täglich“ 1 % (≈ 28/Woche), „Araor online für Freitag-APK“ 1 % (≈ 112/Woche), „Unabhängige Kontingent-Kontrolle“ < 1 % (≈ 21/Woche), „Archiv-Runde team (alle 6 h)“ < 1 % (≈ 21/Woche); 95 % nicht aus Routinen.
- Regel 6 (≥ 50 % vor Sa 00:00, ≥ 90 %): noch nicht erreicht.
- Regel 3: keine laufenden `codex`-Prozesse → kein Verstoß (Grenze 3, nur 07–22 Uhr).
- Regel 5 Archiv: Aufteilung nach Routine nennt „Archiv-Runde team (alle 6 h)“ mit < 1 % und ca. 21 Läufen/Woche. Ein 6-h-Takt sind ca. 28 Läufe/Woche. Nicht deutlich häufiger → kein Verstoß feststellbar.
- **Codex 5-h-Fenster:** aktueller Stand nicht messbar. Letzter Eintrag 10.12. 13:26 zeigte 25 %; das Fenster wurde um 15:35 zurückgesetzt, danach gibt es keinen `rate_limits`-Eintrag und keine laufenden Codex-Prozesse. Eine Drohung, dass das Fenster voll läuft, ist nicht feststellbar.
- **Codex Woche:** 4,0 % (letzter Eintrag 10.12. 13:26), unter linear 12,8 %.
- **agy:** 99,5 % verbraucht (0,5 % übrig), Reset Mo 14.12. 12:49.

## Nicht messbar
- **Codex 5-h-Fenster (aktuell):** kein `rate_limits`-Eintrag nach dem Fenster-Reset 10.12. 15:35. Fehlt: ein Codex-Lauf, der einen neuen Eintrag schreibt.
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **Nano Banana:** nur Skript-Schätzung (28,13 $ gesamt, unverändert). Fehlt: Stand des Prepaid-Guthabens beim Anbieter.
- **ElevenLabs:** kein Live-Zähler. Letzter Log-Stand in `team/sound/kosten_log.md` (10.12.): 2.888 / 263.515 Credits. Fehlt: aktueller Abo-/Zeichenzähler aus dem ElevenLabs-Konto.
