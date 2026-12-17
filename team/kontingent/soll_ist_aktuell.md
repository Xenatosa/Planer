# Kontingent Soll/Ist – aktueller Stand

**Stand:** Do 17.12.2026 16:03 Europe/Berlin · Epochen Kontingent (Vollmessung 16 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus neu seit Reset Do 17.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 17.12. 09:43 → Do 24.12. 09:43 | 6,3 h | 168 h | 14 % (Obergrenze, 1. Kalendertag) | 10,3 % | −3,7 Pp | 161,7 h |
| Codex 5-h-Fenster | ca. 13:09 → Do 17.12. 18:09 | ca. 2,9 h | 5 h | – | 18,0 % | – | 2,1 h |
| Codex Woche | Mi 16.12. 07:00 → Mi 23.12. 07:00 | 33,1 h | 168 h | 19,7 % (linear) | 20,0 % | +0,3 Pp | 134,9 h |
| agy Woche (Gemini 4 Hydrogen) | angezeigter Reset Do 24.12. 16:02, wandert mit der Abfrage | nicht bestimmbar | 168 h | nicht bestimmbar | 0 % | – | angezeigt ca. 7 Tage |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 0,0 % (17.12.).
- Tagesverbrauch: 10,3 % − 0,0 % = **10,3 Pp von 14 Pp** → **im Tagesbudget**, noch 3,7 Pp bis zur Grenze. Kein Sparbetrieb.
- Vollmessung 12:06: 6,3 % → bis 16:03 +4,0 Pp in ca. 3,95 h ≈ **1,0 Pp/h**.
- Stundenwert 15:11: 10,3 % → bis 16:03 unverändert (Tempo seitdem ≈ 0).
- Seit Reset 09:43 (0 %) → 16:03 (10,3 %): +10,3 Pp in ca. 6,3 h ≈ **1,6 Pp/h**.
- **Hochrechnung Tagesbudget 14 Pp** (Rest 3,7 Pp): beim Tempo seit 12:06 (ca. 1,0 Pp/h) etwa **19:40**, beim Tempo seit Reset (ca. 1,6 Pp/h) etwa **18:20**, beim Tempo seit 15:11 heute nicht. Falls erreicht: Sparbetrieb bis Fr 18.12. 07:00.
- Hochrechnung 75 % (Rest 64,7 Pp): beim Tempo seit Reset frühestens Sa 19.12., nicht nah.
- Regel 6: 50 % vor Samstag 00:00 nicht erreicht (10,3 %). 90 % nicht erreicht.

## Bewertung
- **Grok-Plan:** 10,3 % ≤ Obergrenze 14 % → **im Rahmen**, Abstand −3,7 Pp.
- **Warnung:** Das Tagesbudget von 14 Pp könnte heute Abend (ca. 18:20–19:40) erreicht werden, wenn das Tempo seit Reset bzw. seit 12:06 anhält. Seit 15:11 kein Anstieg.
- Aufteilung nach Bot diese Woche (Anteile am Grok-Bot-Verbrauch): New Bot 40 %, Epochen Game Designer 24 %, Epochen Kritiker 16 %, Epochen Kontingent 12 %, Epochen Archiv 2 %, übrige Bots 6 %. Größte Verbraucher: New Bot, Epochen Game Designer, Epochen Kritiker.
- Routinen: „Grok-Verbrauch stündlich prüfen“ 8 % (ca. 119 Läufe/Woche), „Archiv-Runde team (alle 6 h)“ 2 % (ca. 21 Läufe/Woche), „Kontingent-Messung 4x täglich“ 1 % (ca. 28), „Original-Abgleich weiter anstoßen“ 1 % (ca. 49), „Unabhängige Kontingent-Kontrolle“ < 1 % (ca. 21), nicht aus Routinen 88 %.
- Regel 3: 1 laufender Codex-Job (GDD v1.8.0 Phase 3 seit 15:12), Messung 16:03 innerhalb 07–22 Uhr → unter der Grenze von 3, kein Verstoß.
- Regel 5 Archiv: ca. 21 Läufe/Woche laut Aufteilung, 6-h-Takt wären 28/Woche → nicht deutlich häufiger, kein Verstoß erkennbar.
- **Codex 5-h-Fenster:** 18,0 %, Reset 18:09. Tempo seit Fensterbeginn ca. 13:09 ≈ 6,2 Pp/h. Hochrechnung zum Reset ca. 31 % → **droht nicht vollzulaufen**.
- **Codex Woche:** 20,0 %, 0,3 Pp über linear 19,7 %. Reset Mi 23.12. 07:00.
- **agy:** 0 % verbraucht (100 % übrig). Angezeigter Reset Do 24.12. 16:02; wandert mit der Abfrage, daher kein festes lineares Soll.

## Nicht messbar
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **agy lineares Soll:** angezeigter Reset wandert mit der Abfrage, solange nichts verbraucht ist. Fehlt: ein fester Zyklusbeginn.
- **Bezahlte APIs:** nur Log-/Skriptstände, kein Live-Zähler.
