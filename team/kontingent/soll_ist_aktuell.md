# Kontingent Soll/Ist – aktueller Stand

**Stand:** Do 10.12.2026 20:09 Europe/Berlin · Epochen Kontingent (Vollmessung 20 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Neuer Grok-Zyklus seit Reset Do 10.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 10.12. 09:43 → Do 17.12. 09:43 | 10,43 h | 168 h | 14 % (Obergrenze, Tag 1) | 30,4 % | +16,4 Pp (Überzug) | 157,6 h |
| Codex 5-h-Fenster | seit Reset Do 10.12. 15:35 | – | 5 h | – | nicht messbar (letzter Eintrag 13:26: 25,0 %, vor dem Reset) | – | – |
| Codex Woche | Do 10.12. 10:35 → Do 17.12. 10:35 | 9,57 h | 168 h | 5,7 % (linear) | 4,0 % (letzter Eintrag 13:26) | −1,7 Pp | 158,4 h |
| agy Woche (Gemini 4 Hydrogen) | Mo 07.12. 12:49 → Mo 14.12. 12:49 | 79,33 h | 168 h | 47,2 % (linear) | 99,5 % | +52,3 Pp | 88,7 h |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 0,0 % (10.12., Wochen-Reset 09:43).
- Tagesverbrauch: 30,4 − 0,0 = **30,4 Pp** von 14 Pp → **Tagesbudget überschritten** (um 16,4 Pp). Sparbetrieb bis Fr 11.12. 07:00 (bereits um 12:50 gemeldet).
- Tempo: 16:03 (30,1 %) → 20:09 (30,4 %): +0,3 Pp in 4,10 h ≈ **0,07 Pp/h**. 19:44 (Stundenwert 30,3 %) → 20:09: +0,1 Pp in 0,42 h ≈ **0,24 Pp/h**.
- Hochrechnung 75 %: beim Tempo seit 16:03 (0,07 Pp/h) und seit 19:44 (0,24 Pp/h) erst nach dem Wochen-Reset Do 17.12. 09:43 (bis So 13.12. 22:00 wären es beim schnelleren Tempo etwa +18 Pp, also rund 48 %).
- Hochrechnung 50 % (Regel 6, vor Sa 00:00): beim Tempo seit 19:44 (0,24 Pp/h) gegen Mo 14.12. ca. 06:00; beim Tempo seit 16:03 deutlich später. **Nicht vor Samstag.**

## Bewertung
- **Grok-Plan:** 30,4 % > Obergrenze 14 % → **Überzug +16,4 Pp** (16:03: +16,1 Pp). Verursacher laut Aufteilung nach Bot diese Woche: Epochen Arbeitsliste 26 %, Epochen Kritiker 21 %, Epochen Game Designer 16 %, Epochen Aufseher 9 %, Epochen Sound 6 %, übrige Bots 22 %.
- Routinen: „Grok-Verbrauch stündlich prüfen“ 2 % (≈ 238 Läufe/Woche laut Bericht), „Kontingent-Messung 4x täglich“ 1 % (≈ 28/Woche), „Araor online für Freitag-APK“ 1 % (≈ 112/Woche), „Unabhängige Kontingent-Kontrolle“ < 1 % (≈ 21/Woche), „Archiv-Runde team (alle 6 h)“ < 1 % (≈ 21/Woche); 96 % nicht aus Routinen.
- Regel 6 (≥ 50 % vor Sa 00:00, ≥ 90 %): noch nicht erreicht.
- Regel 3: keine laufenden `codex`-Prozesse → kein Verstoß (Grenze 3, nur 07–22 Uhr).
- Regel 5 Archiv: Aufteilung nach Routine nennt „Archiv-Runde team (alle 6 h)“ mit < 1 % und ca. 21 Läufen/Woche. Ein 6-h-Takt sind ca. 28 Läufe/Woche. Nicht deutlich häufiger → kein Verstoß feststellbar.
- **Codex 5-h-Fenster:** aktueller Stand nicht messbar. Letzter Eintrag 13:26 zeigte 25 %; das Fenster wurde um 15:35 zurückgesetzt, danach gibt es keinen `rate_limits`-Eintrag und keine laufenden Codex-Prozesse. Eine Drohung, dass das Fenster voll läuft, ist nicht feststellbar.
- **Codex Woche:** 4,0 % (letzter Eintrag 13:26), unter linear 5,7 %.
- **agy:** 99,5 % verbraucht (0,5 % übrig), Reset Mo 14.12. 12:49.

## Nicht messbar
- **Codex 5-h-Fenster (aktuell):** kein `rate_limits`-Eintrag nach dem Fenster-Reset 15:35. Fehlt: ein Codex-Lauf, der einen neuen Eintrag schreibt.
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **Nano Banana:** nur Skript-Schätzung (28,13 $ gesamt, unverändert). Fehlt: Stand des Prepaid-Guthabens beim Anbieter.
- **ElevenLabs:** kein lokaler Kostenstand. Fehlt: Abo-/Zeichenstand aus dem ElevenLabs-Konto.
