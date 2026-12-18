# Kontingent Soll/Ist – aktueller Stand

**Stand:** Fr 18.12.2026 19:59 Europe/Berlin · Epochen Kontingent (Vollmessung 20 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus seit Reset Do 17.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 17.12. 09:43 → Do 24.12. 09:43 | 34,3 h | 168 h | 28 % (Obergrenze, 2. Kalendertag) | 30,8 % | **+2,8 Pp (über Obergrenze)** | 133,7 h |
| Codex 5-h-Fenster | letzter Eintrag 12:38, Fenster-Reset 13:20 abgelaufen | – | 5 h | – | nicht messbar (letzter Eintrag 46,0 %) | – | – |
| Codex Woche | Mi 16.12. 07:00 → Mi 23.12. 07:00 | 61,0 h | 168 h | 36,3 % (linear) | 30,0 % (letzter Eintrag 12:38) | −6,3 Pp | 107,0 h |
| agy Woche (Gemini 4 Hydrogen) | angezeigter Reset Fr 25.12. 19:59, wandert mit der Abfrage | nicht bestimmbar | 168 h | nicht bestimmbar | 0 % | – | angezeigt ca. 7 Tage |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 12,2 % (18.12.).
- Tagesverbrauch: 30,8 % − 12,2 % = **18,6 Pp von 14 Pp** → **Tagesbudget überschritten (um 4,6 Pp)**. **Sparbetrieb bis Sa 19.12. 07:00** (nur Dringendes und Fabians direkte Aufträge). Bereits seit 11:16 überschritten.
- Vollmessung 16:09: 30,6 % → bis 19:59 +0,2 Pp in ca. 3,8 h ≈ **0,05 Pp/h**.
- Stundenwert 19:11: 30,8 % → bis 19:59 +0,0 Pp.
- Seit 12:06 (29 %, ganzzahlig) → 19:59 (30,8 %): +1,8 Pp in ca. 7,9 h ≈ **0,23 Pp/h**.
- Seit 08:07 (12,6 %) → 19:59 (30,8 %): +18,2 Pp in ca. 11,9 h ≈ **1,53 Pp/h**.
- Seit Reset 09:43 (0 %) → 19:59 (30,8 %): ≈ **0,90 Pp/h**.
- Tagesbudget 14 Pp ist bereits überschritten.
- **Hochrechnung 75 %** (Rest 44,2 Pp): beim Tempo seit 16:09 ca. **Sa 23.01.2027**; seit 12:06 ca. **Sa 26.12. 21:33** (beide nach So 22:00). Seit 08:07 ca. **So 20.12. 00:48**; seit Reset ca. **So 20.12. 21:09**. Die beiden letzten Tempi lägen vor So 20.12. 22:00, gelten aber nur, falls das Vormittagstempo zurückkehrt.
- Hochrechnung 50 % (Regel 6, vor Sa 00:00): beim aktuellen Tempo nicht vor Sa 19.12. 00:00; seit Reset ca. Sa 19.12. 17:20. Aktuell 30,8 %, Schwelle 50 % noch nicht erreicht.

## Bewertung
- **Grok-Plan:** 30,8 % > Obergrenze 28 % → **Überzug +2,8 Pp**. Tagesbudget überschritten → **Sparbetrieb bis Sa 19.12. 07:00**. Seit 16:09 nur +0,2 Pp.
- Aufteilung nach Bot diese Woche (Anteile am Grok-Bot-Verbrauch): Epochen Game Designer 21 %, Epochen Kritiker 21 %, New Bot 20 %, Epochen Sound 10 %, Epochen Arbeitsliste 7 %, übrige Bots 21 %.
- Freitag-Anteile am Wochenverbrauch: Epochen Kritiker 15 %, Epochen Sound 10 %, Epochen Game Designer 8 %, Epochen Arbeitsliste 7 %, New Bot 7 %, übrige 13 %.
- Routinen: „Grok-Verbrauch stündlich prüfen“ 5 % (ca. 119 Läufe/Woche), „Archiv-Runde team (alle 6 h)“ 2 % (ca. 21), „Kontingent-Messung 4x täglich“ 1 % (ca. 28), „Täglicher Producer-Status an New Bot“ 1 % (ca. 5), „Täglicher Arbeitslisten-Abgleich“ <1 % (ca. 7), übrige Routinen 2 %. Nicht aus Routinen: 89 %.
- Regel 3: 0 laufende codex-exec-Prozesse, Messung 19:59 innerhalb 07–22 Uhr → kein Verstoß.
- Regel 5 Archiv: ca. 21 Läufe/Woche laut Aufteilung, 6-h-Takt wären 28/Woche → kein Verstoß erkennbar.
- **Codex 5-h-Fenster:** nicht messbar. Letzter Eintrag 12:38: 46,0 %, dessen Reset 13:20 ist abgelaufen. Seitdem keine neuere Sitzung. Fehlt: ein Codex-Lauf mit neuem `rate_limits`-Eintrag. Kein Hinweis auf Volllaufen.
- **Codex Woche:** 30,0 % (Eintrag 12:38), 6,3 Pp unter linear 36,3 %. Reset Mi 23.12. 07:00.
- **agy:** 0 % verbraucht (100 % übrig). Angezeigter Reset Fr 25.12. 19:59; wandert mit der Abfrage, daher kein festes lineares Soll.

## Nicht messbar
- **Codex 5-h-Fenster:** letzter Eintrag gehört zu einem abgelaufenen Fenster. Fehlt: ein Codex-Lauf, der einen neuen `rate_limits`-Eintrag schreibt.
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **agy lineares Soll:** angezeigter Reset wandert mit der Abfrage, solange nichts verbraucht ist. Fehlt: ein fester Zyklusbeginn.
- **Bezahlte APIs:** nur Log-/Skriptstände, kein Live-Zähler.
