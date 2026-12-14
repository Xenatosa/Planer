# Kontingent Soll/Ist – aktueller Stand

**Stand:** Mo 14.12.2026 08:10 Europe/Berlin · Epochen Kontingent (Vollmessung 8 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus seit Reset Do 10.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 10.12. 09:43 → Do 17.12. 09:43 | 94,46 h | 168 h | 70 % (Obergrenze, Tag 5) | 33 % (ganzzahlig gemeldet) | −37 Pp | 73,5 h |
| Codex 5-h-Fenster | Mo 14.12. 07:44 → Mo 14.12. 12:44 | 0,43 h | 5 h | – | 1,0 % | – | 4,6 h |
| Codex Woche | Sa 12.12. 14:50 → Sa 19.12. 14:50 | 41,34 h | 168 h | 24,6 % (linear) | 1,0 % | −23,6 Pp | 126,7 h |
| agy Woche (Gemini 4 Hydrogen) | Mo 07.12. 12:49 → Mo 14.12. 12:49 | 163,35 h | 168 h | 97,2 % (linear) | 99,5 % | +2,3 Pp | 4,6 h |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 32,6 % (14.12.).
- Tagesverbrauch: Nutzungsbericht 08:10 nennt 33 % (nur ganze Prozent). Stundenwert 07:37: 32,6 %. Tagesverbrauch damit unter 1 Pp von 14 Pp (bei Rundung höchstens ca. 0,9 Pp) → **im Tagesbudget**. Kein Sparbetrieb.
- Tempo: 13.12. 20:08 (32,5 %) → 14.12. 08:10 (33 %, gerundet): etwa +0,5 Pp in 12,0 h ≈ **0,04 Pp/h**.
- Hochrechnung Tagesbudget 14 Pp: beim Tempo von etwa 0,04 Pp/h heute nicht erreichbar.
- Hochrechnung 75 %: beim gleichen Tempo erst nach dem Wochen-Reset Do 17.12. 09:43 (Rest bis 75 % etwa 42 Pp).

## Bewertung
- **Grok-Plan:** 33 % ≤ Obergrenze 70 % → **im Rahmen**, Abstand −37 Pp.
- Aufteilung nach Bot diese Woche: Epochen Arbeitsliste 24 %, Epochen Kritiker 20 %, Epochen Game Designer 15 %, Epochen Aufseher 8 %, New Bot 8 %, übrige Bots 25 %.
- Routinen: „Kontingent-Messung 4x täglich“ 3 % (≈ 28 Läufe/Woche laut Bericht), „Araor online für Freitag-APK“ 2 % (≈ 112/Woche), „Grok-Verbrauch stündlich prüfen“ 2 % (≈ 238/Woche), „Archiv-Runde team (alle 6 h)“ 1 % (≈ 21/Woche), „Unabhängige Kontingent-Kontrolle“ 1 % (≈ 21/Woche); übrige Routinen ≤ 1 %; nicht aus Routinen 90 %.
- Regel 6 (≥ 50 % vor Samstag oder ≥ 90 % insgesamt): nicht erreicht (33 %).
- Regel 3: 1 laufender `codex exec`-Job (skins_dorfkarte/j10, seit 07:49) → kein Verstoß (Grenze 3, nur 07–22 Uhr). Messung um 08:10, innerhalb 07–22 Uhr.
- Regel 5 Archiv: „Archiv-Runde team (alle 6 h)“ mit 1 % und ca. 21 Läufen/Woche. Ein 6-h-Takt sind ca. 28 Läufe/Woche. Nicht deutlich häufiger → kein Verstoß feststellbar.
- **Codex 5-h-Fenster:** 1,0 % verbraucht, Reset 12:44. Keine Drohung, dass das Fenster vor dem Reset voll läuft.
- **Codex Woche:** 1,0 %, unter linear 24,6 %. Neuer Wochenzyklus, Reset Sa 19.12. 14:50.
- **agy:** 99,5 % verbraucht (0,5 % übrig), Reset Mo 14.12. 12:49.

## Nicht messbar
- **Grok auf eine Nachkommastelle:** CheckSubscriptionUsage meldet heute 33 % ohne Nachkommastelle; die Stunden- und Tagesstartwerte haben eine Nachkommastelle. Tagesverbrauch daher nur als Spanne.
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **Nano Banana:** nur Skript-Schätzung (28,13 $ gesamt, unverändert). Fehlt: Stand des Prepaid-Guthabens beim Anbieter.
- **ElevenLabs:** kein Live-Zähler. Letzter Log-Stand in `team/sound/kosten_log.md` (10.12.): 2.888 / 263.515 Credits. Fehlt: aktueller Abo-/Zeichenzähler aus dem ElevenLabs-Konto.
