# Kontingent Soll/Ist – aktueller Stand

**Stand:** Fr 11.12.2026 16:02 Europe/Berlin · Epochen Kontingent (Vollmessung 16 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Neuer Grok-Zyklus seit Reset Do 10.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 10.12. 09:43 → Do 17.12. 09:43 | 30,32 h | 168 h | 28 % (Obergrenze, Tag 2) | 31 % (Bericht ganzzahlig; Stundenwert 15:42: 31,0 %) | +3,0 Pp (Überzug) | 137,7 h |
| Codex 5-h-Fenster | seit Reset Do 10.12. 15:35 | – | 5 h | – | nicht messbar (letzter Eintrag 10.12. 13:26: 25,0 %, vor dem Reset) | – | – |
| Codex Woche | Do 10.12. 10:35 → Do 17.12. 10:35 | 29,45 h | 168 h | 17,5 % (linear) | 4,0 % (letzter Eintrag 10.12. 13:26) | −13,5 Pp | 138,6 h |
| agy Woche (Gemini 4 Hydrogen) | Mo 07.12. 12:49 → Mo 14.12. 12:49 | 99,22 h | 168 h | 59,1 % (linear) | 99,5 % | +40,4 Pp | 68,8 h |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 30,5 % (11.12.).
- Tagesverbrauch: 31,0 − 30,5 = **0,5 Pp** von 14 Pp → **im Tagesbudget**. Kein Sparbetrieb. Der Nutzungsbericht nennt 31 % (ganzzahlig); der Stundenwert 15:42 steht auf 31,0 %.
- Tempo: 11.12. 12:03 (30,9 %) → 16:02 (31 %): +0,1 Pp in 3,98 h ≈ **0,03 Pp/h**. 11.12. 00:14 (Tagesstart 30,5 %) → 16:02: +0,5 Pp in 15,8 h ≈ **0,03 Pp/h**. Stundenwert 15:42: 31,0 % → seitdem +0,0 Pp.
- Hochrechnung Tagesbudget 14 Pp: beim Tempo seit 12:03 (0,03 Pp/h) heute nicht erreichbar (Rest bis 14 Pp: 13,5 Pp).
- Hochrechnung 75 %: beim gleichen Tempo erst nach dem Wochen-Reset Do 17.12. 09:43.
- Hochrechnung 50 % (Regel 6, vor Sa 00:00): beim gleichen Tempo **nicht vor Samstag**.

## Bewertung
- **Grok-Plan:** 31 % > Obergrenze 28 % → **Überzug +3,0 Pp** (12:03: +2,9 Pp). Der Überzug stammt vom 10.12. (Tagesverbrauch dort 30,4 Pp). Verursacher laut Aufteilung nach Bot diese Woche: Epochen Arbeitsliste 25 %, Epochen Kritiker 21 %, Epochen Game Designer 16 %, Epochen Aufseher 9 %, Epochen Sound 6 %, übrige Bots 23 %.
- Routinen: „Grok-Verbrauch stündlich prüfen“ 2 % (≈ 238 Läufe/Woche laut Bericht), „Kontingent-Messung 4x täglich“ 2 % (≈ 28/Woche), „Araor online für Freitag-APK“ 1 % (≈ 112/Woche), „Unabhängige Kontingent-Kontrolle“ < 1 % (≈ 21/Woche), „Archiv-Runde team (alle 6 h)“ < 1 % (≈ 21/Woche); übrige Routinen 1 %.
- Regel 6 (≥ 50 % vor Sa 00:00, ≥ 90 %): noch nicht erreicht.
- Regel 3: keine laufenden `codex`-Prozesse → kein Verstoß (Grenze 3, nur 07–22 Uhr). Messung um 16:02, innerhalb 07–22 Uhr.
- Regel 5 Archiv: Aufteilung nach Routine nennt „Archiv-Runde team (alle 6 h)“ mit < 1 % und ca. 21 Läufen/Woche. Ein 6-h-Takt sind ca. 28 Läufe/Woche. Nicht deutlich häufiger → kein Verstoß feststellbar.
- **Codex 5-h-Fenster:** aktueller Stand nicht messbar. Letzter Eintrag 10.12. 13:26 zeigte 25 %; das Fenster wurde um 15:35 zurückgesetzt, danach gibt es keinen `rate_limits`-Eintrag und keine laufenden Codex-Prozesse. Eine Drohung, dass das Fenster voll läuft, ist nicht feststellbar.
- **Codex Woche:** 4,0 % (letzter Eintrag 10.12. 13:26), unter linear 17,5 %.
- **agy:** 99,5 % verbraucht (0,5 % übrig), Reset Mo 14.12. 12:49.

## Nicht messbar
- **Codex 5-h-Fenster (aktuell):** kein `rate_limits`-Eintrag nach dem Fenster-Reset 10.12. 15:35. Fehlt: ein Codex-Lauf, der einen neuen Eintrag schreibt.
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **Nano Banana:** nur Skript-Schätzung (28,13 $ gesamt, unverändert). Fehlt: Stand des Prepaid-Guthabens beim Anbieter.
- **ElevenLabs:** kein Live-Zähler. Letzter Log-Stand in `team/sound/kosten_log.md` (10.12.): 2.888 / 263.515 Credits. Fehlt: aktueller Abo-/Zeichenzähler aus dem ElevenLabs-Konto.
