# Kontingent Soll/Ist – aktueller Stand

**Stand:** So 13.12.2026 12:09 Europe/Berlin · Epochen Kontingent (Vollmessung 12 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus seit Reset Do 10.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 10.12. 09:43 → Do 17.12. 09:43 | 74,44 h | 168 h | 56 % (Obergrenze, Tag 4) | 32,2 % | −23,8 Pp | 93,6 h |
| Codex 5-h-Fenster | seit Reset Do 10.12. 15:35 | – | 5 h | – | nicht messbar (letzter Eintrag 10.12. 13:26: 25,0 %, vor dem Reset) | – | – |
| Codex Woche | Do 10.12. 10:35 → Do 17.12. 10:35 | 73,58 h | 168 h | 43,8 % (linear) | 4,0 % (letzter Eintrag 10.12. 13:26) | −39,8 Pp | 94,4 h |
| agy Woche (Gemini 4 Hydrogen) | Mo 07.12. 12:49 → Mo 14.12. 12:49 | 143,34 h | 168 h | 85,3 % (linear) | 99,5 % | +14,2 Pp | 24,7 h |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 32,0 % (13.12.).
- Tagesverbrauch: 32,2 − 32,0 = **0,2 Pp** von 14 Pp → **im Tagesbudget**. Kein Sparbetrieb. Stundenwert 11:37: 32,2 % → seitdem +0,0 Pp.
- Tempo: 13.12. 08:00 (32,1 %) → 12:09 (32,2 %): +0,1 Pp in 4,16 h ≈ **0,02 Pp/h**.
- Hochrechnung Tagesbudget 14 Pp: beim Tempo von 0,02 Pp/h heute nicht erreichbar (Rest bis 14 Pp: 13,8 Pp).
- Hochrechnung 75 %: beim gleichen Tempo erst nach dem Wochen-Reset Do 17.12. 09:43 (Rest 42,8 Pp).

## Bewertung
- **Grok-Plan:** 32,2 % ≤ Obergrenze 56 % → **im Rahmen**, Abstand −23,8 Pp.
- Aufteilung nach Bot diese Woche: Epochen Arbeitsliste 24 %, Epochen Kritiker 20 %, Epochen Game Designer 15 %, Epochen Aufseher 9 %, New Bot 7 %, übrige Bots 25 %.
- Routinen: „Kontingent-Messung 4x täglich“ 2 % (≈ 28 Läufe/Woche laut Bericht), „Grok-Verbrauch stündlich prüfen“ 2 % (≈ 238/Woche), „Araor online für Freitag-APK“ 2 % (≈ 112/Woche), „Unabhängige Kontingent-Kontrolle“ 1 % (≈ 21/Woche), „Archiv-Runde team (alle 6 h)“ 1 % (≈ 21/Woche); übrige Routinen 1 %; nicht aus Routinen 91 %.
- Regel 6 (≥ 90 % insgesamt): nicht erreicht (32,2 %).
- Regel 3: keine laufenden `codex`-Prozesse → kein Verstoß (Grenze 3, nur 07–22 Uhr). Messung um 12:09, innerhalb 07–22 Uhr.
- Regel 5 Archiv: „Archiv-Runde team (alle 6 h)“ mit 1 % und ca. 21 Läufen/Woche. Ein 6-h-Takt sind ca. 28 Läufe/Woche. Nicht deutlich häufiger → kein Verstoß feststellbar.
- **Codex 5-h-Fenster:** aktueller Stand nicht messbar. Letzter Eintrag 10.12. 13:26 zeigte 25 %; das Fenster wurde um 15:35 zurückgesetzt, danach gibt es keinen `rate_limits`-Eintrag und keine laufenden Codex-Prozesse. Eine Drohung, dass das Fenster voll läuft, ist nicht feststellbar.
- **Codex Woche:** 4,0 % (letzter Eintrag 10.12. 13:26), unter linear 43,8 %.
- **agy:** 99,5 % verbraucht (0,5 % übrig), Reset Mo 14.12. 12:49.

## Nicht messbar
- **Codex 5-h-Fenster (aktuell):** kein `rate_limits`-Eintrag nach dem Fenster-Reset 10.12. 15:35. Fehlt: ein Codex-Lauf, der einen neuen Eintrag schreibt.
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **Nano Banana:** nur Skript-Schätzung (28,13 $ gesamt, unverändert). Fehlt: Stand des Prepaid-Guthabens beim Anbieter.
- **ElevenLabs:** kein Live-Zähler. Letzter Log-Stand in `team/sound/kosten_log.md` (10.12.): 2.888 / 263.515 Credits. Fehlt: aktueller Abo-/Zeichenzähler aus dem ElevenLabs-Konto.
