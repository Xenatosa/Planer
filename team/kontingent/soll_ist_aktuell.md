# Kontingent Soll/Ist – aktueller Stand

**Stand:** Fr 18.12.2026 12:06 Europe/Berlin · Epochen Kontingent (Vollmessung 12 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus seit Reset Do 17.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 17.12. 09:43 → Do 24.12. 09:43 | 26,4 h | 168 h | 28 % (Obergrenze, 2. Kalendertag) | 29 % (Anzeige ganzzahlig) | **+1 Pp (über Obergrenze)** | 141,6 h |
| Codex 5-h-Fenster | 18.12. 08:20 → 18.12. 13:20 | 3,8 h | 5 h | – | 43,0 % | – | 1,2 h |
| Codex Woche | Mi 16.12. 07:00 → Mi 23.12. 07:00 | 53,1 h | 168 h | 31,6 % (linear) | 30,0 % | −1,6 Pp | 114,9 h |
| agy Woche (Gemini 4 Hydrogen) | angezeigter Reset Fr 25.12. 12:05, wandert mit der Abfrage | nicht bestimmbar | 168 h | nicht bestimmbar | 0 % | – | angezeigt ca. 7 Tage |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 12,2 % (18.12.).
- Tagesverbrauch: 29 % − 12,2 % = **16,8 Pp von 14 Pp** → **Tagesbudget überschritten (um 2,8 Pp)**. **Sparbetrieb bis Sa 19.12. 07:00** (nur Dringendes und Fabians direkte Aufträge). Die stündliche Prüfung hatte um 11:16 bereits 27,2 % (Tagesverbrauch 15,0 Pp) und a14 vermerkt.
- Vollmessung 08:07: 12,6 % → bis 12:06 +16,4 Pp in ca. 4,0 h ≈ **4,1 Pp/h**.
- Stundenwert 11:16: 27,2 % → bis 12:06 +1,8 Pp in ca. 0,8 h ≈ **2,2 Pp/h**.
- Seit Reset 09:43 (0 %) → 12:06 (29 %): ≈ **1,1 Pp/h**.
- **Hochrechnung 75 %** (Rest 46 Pp): beim Tempo seit 08:07 ca. **Fr 18.12. 23:12**, seit 11:16 ca. **Sa 19.12. 08:57**, seit Reset ca. **So 20.12. 05:54** – bei allen drei Tempi vor So 20.12. 22:00.
- Hochrechnung 50 % (Regel 6, vor Sa 00:00): beim Tempo seit 08:07 ca. Fr 17:09, seit 11:16 ca. Fr 21:36, seit Reset ca. Sa 07:10.

## Bewertung
- **Grok-Plan:** 29 % > Obergrenze 28 % → **Überzug ca. +1 Pp**. Tagesbudget überschritten → **Sparbetrieb**.
- Aufteilung nach Bot diese Woche (Anteile am Grok-Bot-Verbrauch): Epochen Game Designer 22 %, Epochen Kritiker 22 %, New Bot 21 %, Epochen Arbeitsliste 8 %, Epochen Sound 8 %, übrige Bots 19 %. Größte Verbraucher: Epochen Game Designer, Epochen Kritiker, New Bot.
- Routinen: „Grok-Verbrauch stündlich prüfen“ 4 % (ca. 119 Läufe/Woche), „Archiv-Runde team (alle 6 h)“ 1 % (ca. 21), „Kontingent-Messung 4x täglich“ 1 % (ca. 28), „Täglicher Producer-Status an New Bot“ 1 % (ca. 5), „Täglicher Arbeitslisten-Abgleich“ 1 % (ca. 7), übrige Routinen 1 %. Nicht aus Routinen: 91 %.
- Regel 3: 1 laufender codex-exec-Prozess (seit 09:29, GDD v180 Lauf 5c), Messung 12:06 innerhalb 07–22 Uhr → kein Verstoß.
- Regel 5 Archiv: ca. 21 Läufe/Woche laut Aufteilung, 6-h-Takt wären 28/Woche → kein Verstoß erkennbar.
- **Codex 5-h-Fenster:** 43,0 %, Reset 13:20. Tempo seit Fensterbeginn 08:20 ≈ 11,4 Pp/h → bis Reset hochgerechnet ca. 57 %. **Droht nicht vollzulaufen.**
- **Codex Woche:** 30,0 %, 1,6 Pp unter linear 31,6 %. Reset Mi 23.12. 07:00.
- **agy:** 0 % verbraucht (100 % übrig). Angezeigter Reset Fr 25.12. 12:05; wandert mit der Abfrage, daher kein festes lineares Soll.

## Nicht messbar
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **agy lineares Soll:** angezeigter Reset wandert mit der Abfrage, solange nichts verbraucht ist. Fehlt: ein fester Zyklusbeginn.
- **Bezahlte APIs:** nur Log-/Skriptstände, kein Live-Zähler.
