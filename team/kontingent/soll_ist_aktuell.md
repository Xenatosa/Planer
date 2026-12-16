# Kontingent Soll/Ist – aktueller Stand

**Stand:** Mi 16.12.2026 20:04 Europe/Berlin · Epochen Kontingent (Vollmessung 20 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus seit Reset Do 10.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 10.12. 09:43 → Do 17.12. 09:43 | 154,4 h | 168 h | 98 % (Obergrenze, Tag 7) | 60,5 % | −37,5 Pp | 13,6 h |
| Codex 5-h-Fenster | Fenster bis Do 17.12. 00:00 (Eintrag 20:03) | – | 5 h | – | 5,0 % | – | ca. 3,9 h |
| Codex Woche | Mi 16.12. 07:00 → Mi 23.12. 07:00 | 13,1 h | 168 h | 7,8 % (linear) | 4,0 % | −3,8 Pp | 154,9 h |
| agy Woche (Gemini 4 Hydrogen) | angezeigter Reset Mi 23.12. 20:03, wandert mit der Abfrage | nicht bestimmbar | 168 h | nicht bestimmbar | 0 % | – | angezeigt ca. 7 Tage |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 50,2 % (16.12., Datei 00:16).
- Tagesverbrauch: 60,5 % − 50,2 % = **10,3 Pp von 14 Pp** → **im Tagesbudget**, noch 3,7 Pp bis zur Grenze. Kein Sparbetrieb.
- Stundenwert 19:39: 60,1 % → bis 20:03 +0,4 Pp.
- Tempo seit 16:10 (59,1 %) → 20:03 (60,5 %): +1,4 Pp in ca. 3,9 h ≈ **0,36 Pp/h**.
- Tempo seit Tagesstart 00:16 (50,2 %) → 20:03 (60,5 %): +10,3 Pp in ca. 19,8 h ≈ **0,52 Pp/h**.
- Stundenplan (Ergänzung 10.12. 10:28, 14 Pp auf 07–22 Uhr ≈ 0,93 Pp/h): seit 07:00 ca. 13,1 h → Plan ca. 12,1 Pp; Tagesverbrauch 10,3 Pp liegt darunter. Tempo seit 16:10 ca. 0,36 Pp/h liegt unter 1,5 Pp/h.
- Hochrechnung Tagesbudget 14 Pp (Rest 3,7 Pp): beim Tempo seit 16:10 (ca. 0,36 Pp/h) in ca. 10,3 h (ca. Do 06:20), beim Tagesdurchschnitt (ca. 0,52 Pp/h) in ca. 7,1 h (ca. Do 03:10). Beide Zeitpunkte liegen nach Mitternacht, das Tagesbudget wird heute bei diesem Tempo also nicht erreicht.
- Hochrechnung 75 % (Rest 14,5 Pp): beim Tempo seit 16:10 und beim Tagesdurchschnitt jeweils nach dem Reset Do 17.12. 09:43.
- Regel 6: 50 % bereits am Di 15.12. erreicht (vor Samstag 00:00), Stand jetzt 60,5 %. 90 % nicht erreicht.

## Bewertung
- **Grok-Plan:** 60,5 % ≤ Obergrenze 98 % → **im Rahmen**, Abstand −37,5 Pp.
- Tagesbudget: 10,3 von 14 Pp verbraucht. Keine nahe Grenze.
- Aufteilung nach Bot diese Woche (Anteile am Grok-Bot-Verbrauch): New Bot 21 %, Epochen Kritiker 18 %, Epochen Arbeitsliste 17 %, Epochen Game Designer 9 %, Epochen Aufseher 6 %, übrige Bots 29 %.
- Routinen: „Kontingent-Messung 4x täglich“ 3 % (≈ 28 Läufe/Woche), „Grok-Verbrauch stündlich prüfen“ 2 % (≈ 238/Woche), „Archiv-Runde team (alle 6 h)“ 1 % (≈ 21/Woche), „Araor online für Freitag-APK“ 1 % (≈ 112/Woche), „Unabhängige Kontingent-Kontrolle“ 1 % (≈ 21/Woche). Nicht aus Routinen: 90 %.
- Regel 3: 1 laufender `codex exec`-Job (Arbeitsordner `/workspace/codex_jobs/skins_dorfkarte/j20`, seit 19:00) → kein Verstoß (Grenze 3, nur 07–22 Uhr). Messung um 20:04, innerhalb 07–22 Uhr.
- Regel 5 Archiv: „Archiv-Runde team (alle 6 h)“ mit 1 % und ca. 21 Läufen/Woche. Ein 6-h-Takt sind ca. 28 Läufe/Woche. Nicht deutlich häufiger → kein Verstoß feststellbar.
- **Codex 5-h-Fenster:** 5,0 % laut Eintrag 20:03, Reset Do 17.12. 00:00. Droht nicht vollzulaufen.
- **Codex Woche:** 4,0 %, 3,8 Pp unter linear 7,8 %. Reset Mi 23.12. 07:00.
- **agy:** 0 % verbraucht (100 % übrig). Angezeigter Reset Mi 23.12. 20:03; der Zeitpunkt liegt etwa 7 Tage nach der Abfrage, daher kein festes lineares Soll.

## Nicht messbar
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **agy lineares Soll:** angezeigter Reset wandert mit der Abfrage, solange nichts verbraucht ist. Fehlt: ein fester Zyklusbeginn.
- **Bezahlte APIs:** nur Log-/Skriptstände, kein Live-Zähler.
