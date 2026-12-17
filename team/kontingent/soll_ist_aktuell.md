# Kontingent Soll/Ist – aktueller Stand

**Stand:** Do 17.12.2026 20:04 Europe/Berlin · Epochen Kontingent (Vollmessung 20 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus seit Reset Do 17.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 17.12. 09:43 → Do 24.12. 09:43 | 10,3 h | 168 h | 14 % (Obergrenze, 1. Kalendertag) | 11,1 % | −2,9 Pp | 157,7 h |
| Codex 5-h-Fenster | ca. 18:14 → Do 17.12. 23:14 | ca. 1,8 h | 5 h | – | 7,0 % | – | 3,2 h |
| Codex Woche | Mi 16.12. 07:00 → Mi 23.12. 07:00 | 37,1 h | 168 h | 22,1 % (linear) | 22,0 % | −0,1 Pp | 130,9 h |
| agy Woche (Gemini 4 Hydrogen) | angezeigter Reset Do 24.12. 20:03, wandert mit der Abfrage | nicht bestimmbar | 168 h | nicht bestimmbar | 0 % | – | angezeigt ca. 7 Tage |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 0,0 % (17.12.).
- Tagesverbrauch: 11,1 % − 0,0 % = **11,1 Pp von 14 Pp** → **im Tagesbudget**, noch 2,9 Pp bis zur Grenze. Kein Sparbetrieb.
- Vollmessung 16:03: 10,3 % → bis 20:04 +0,8 Pp in ca. 4,0 h ≈ **0,2 Pp/h**.
- Stundenwert 19:18: 11,1 % → bis 20:04 unverändert (Tempo seitdem ≈ 0).
- Seit Reset 09:43 (0 %) → 20:04 (11,1 %): +11,1 Pp in ca. 10,3 h ≈ **1,1 Pp/h**.
- **Hochrechnung Tagesbudget 14 Pp** (Rest 2,9 Pp): beim Tempo seit 16:03 (ca. 0,2 Pp/h) etwa Fr 10:30, also heute nicht; beim Tempo seit Reset (ca. 1,1 Pp/h) etwa 22:45; beim Tempo seit 19:18 heute nicht. Die Warnung von 16:03 (Erreichen ca. 18:20–19:40) ist nicht eingetreten.
- Hochrechnung 75 % (Rest 63,9 Pp): beim Tempo seit Reset frühestens Sa 19.12., nicht nah.
- Regel 6: 50 % vor Samstag 00:00 nicht erreicht (11,1 %). 90 % nicht erreicht.

## Bewertung
- **Grok-Plan:** 11,1 % ≤ Obergrenze 14 % → **im Rahmen**, Abstand −2,9 Pp.
- Aufteilung nach Bot diese Woche (Anteile am Grok-Bot-Verbrauch): New Bot 38 %, Epochen Game Designer 27 %, Epochen Kritiker 14 %, Epochen Kontingent 13 %, Epochen Archiv 3 %, übrige Bots 5 %. Größte Verbraucher: New Bot, Epochen Game Designer, Epochen Kritiker.
- Routinen: „Grok-Verbrauch stündlich prüfen“ 8 % (ca. 119 Läufe/Woche), „Archiv-Runde team (alle 6 h)“ 3 % (ca. 21 Läufe/Woche), „Kontingent-Messung 4x täglich“ 2 % (ca. 28), „Original-Abgleich weiter anstoßen“ 1 % (ca. 49), „Unabhängige Kontingent-Kontrolle“ < 1 % (ca. 21).
- Regel 3: 1 laufender Codex-Job (codex exec seit 19:12), Messung 20:04 innerhalb 07–22 Uhr → unter der Grenze von 3, kein Verstoß.
- Regel 5 Archiv: ca. 21 Läufe/Woche laut Aufteilung, 6-h-Takt wären 28/Woche → nicht deutlich häufiger, kein Verstoß erkennbar.
- **Codex 5-h-Fenster:** 7,0 %, Reset 23:14. Tempo seit Fensterbeginn ca. 18:14 ≈ 3,9 Pp/h. Hochrechnung zum Reset ca. 19 % → **droht nicht vollzulaufen**.
- **Codex Woche:** 22,0 %, 0,1 Pp unter linear 22,1 %. Reset Mi 23.12. 07:00.
- **agy:** 0 % verbraucht (100 % übrig). Angezeigter Reset Do 24.12. 20:03; wandert mit der Abfrage, daher kein festes lineares Soll.

## Nicht messbar
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **agy lineares Soll:** angezeigter Reset wandert mit der Abfrage, solange nichts verbraucht ist. Fehlt: ein fester Zyklusbeginn.
- **Bezahlte APIs:** nur Log-/Skriptstände, kein Live-Zähler.
