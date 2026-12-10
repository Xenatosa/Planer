# Kontingent Soll/Ist – aktueller Stand

**Stand:** Do 10.12.2026 16:03 Europe/Berlin · Epochen Kontingent (Vollmessung 16 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Neuer Grok-Zyklus seit Reset Do 10.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 10.12. 09:43 → Do 17.12. 09:43 | 6,33 h | 168 h | 14 % (Obergrenze, Tag 1) | 30,1 % | +16,1 Pp (Überzug) | 161,7 h |
| Codex 5-h-Fenster | seit Reset Do 10.12. 15:35 | – | 5 h | – | nicht messbar (letzter Eintrag 13:26: 25,0 %, vor dem Reset) | – | – |
| Codex Woche | Do 10.12. 10:35 → Do 17.12. 10:35 | 5,47 h | 168 h | 3,3 % (linear) | 4,0 % (letzter Eintrag 13:26) | +0,7 Pp | 162,5 h |
| agy Woche (Gemini 4 Hydrogen) | Mo 07.12. 12:49 → Mo 14.12. 12:49 | 75,24 h | 168 h | 44,8 % (linear) | 99,5 % | +54,7 Pp | 92,8 h |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 0,0 % (10.12., Wochen-Reset 09:43; Korrektur nach dem Fehler, den Stand 11:13 = 13,9 % als Tagesstart zu nehmen).
- Tagesverbrauch: 30,1 − 0,0 = **30,1 Pp** von 14 Pp → **Tagesbudget überschritten** (um 16,1 Pp). Sparbetrieb bis Fr 11.12. 07:00 (bereits um 12:50 gemeldet).
- Tempo: 12:10 (22,5 %) → 16:03 (30,1 %): +7,6 Pp in 3,89 h ≈ **1,96 Pp/h**. 15:42 (Stundenwert 30,0 %) → 16:03: +0,1 Pp in 0,36 h ≈ **0,3 Pp/h** (deutlich gebremst).
- Hochrechnung 75 %: beim Tempo seit 12:10 (1,96 Pp/h) gegen **Fr 11.12. ca. 15:00**; beim Tempo seit 15:42 (0,3 Pp/h) erst nach dem Sonntag.
- Hochrechnung 50 % (Regel 6, vor Sa 00:00): beim Tempo seit 12:10 gegen **Fr 11.12. ca. 02:15**; beim Tempo seit 15:42 gegen So 13.12. ca. 13:40.

## Bewertung
- **Grok-Plan:** 30,1 % > Obergrenze 14 % → **Überzug +16,1 Pp** (12:10: +8,5 Pp). Verursacher laut Aufteilung nach Bot diese Woche: Epochen Arbeitsliste 26 %, Epochen Kritiker 22 %, Epochen Game Designer 16 %, Epochen Aufseher 9 %, Epochen Sound 6 %, übrige Bots 21 %.
- Routinen: „Grok-Verbrauch stündlich prüfen“ 2 % (≈ 238 Läufe/Woche laut Bericht), „Kontingent-Messung 4x täglich“ 1 %, „Araor online für Freitag-APK“ < 1 %, „Unabhängige Kontingent-Kontrolle“ < 1 %; 18 % der übrigen Bots nicht aus Routinen.
- Regel 6 (≥ 50 % vor Sa 00:00, ≥ 90 %): noch nicht erreicht.
- Regel 3: keine laufenden `codex`-Prozesse → kein Verstoß (Grenze 3, nur 07–22 Uhr).
- Regel 5 Archiv: Aufteilung nach Routine listet Epochen Archiv nicht → Häufigkeit nicht messbar, kein Verstoß feststellbar.
- **Codex 5-h-Fenster:** aktueller Stand nicht messbar. Letzter Eintrag 13:26 zeigte 25 %; das Fenster wurde um 15:35 zurückgesetzt, danach gibt es keinen `rate_limits`-Eintrag und keine laufenden Codex-Prozesse. Eine Drohung, dass das Fenster voll läuft, ist nicht feststellbar.
- **Codex Woche:** 4,0 % (letzter Eintrag 13:26), knapp über linear 3,3 %.
- **agy:** 99,5 % verbraucht (0,5 % übrig), Reset Mo 14.12. 12:49.

## Nicht messbar
- **Codex 5-h-Fenster (aktuell):** kein `rate_limits`-Eintrag nach dem Fenster-Reset 15:35. Fehlt: ein Codex-Lauf, der einen neuen Eintrag schreibt.
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **Archiv-Häufigkeit über Verbrauch:** Aufteilung nach Routine listet Epochen Archiv nicht.
- **Nano Banana:** nur Skript-Schätzung (28,13 $ gesamt, unverändert). Fehlt: Stand des Prepaid-Guthabens beim Anbieter.
- **ElevenLabs:** kein lokaler Kostenstand. Fehlt: Abo-/Zeichenstand aus dem ElevenLabs-Konto.
