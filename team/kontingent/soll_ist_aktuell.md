# Kontingent Soll/Ist – aktueller Stand

**Stand:** Mi 16.12.2026 16:10 Europe/Berlin · Epochen Kontingent (Vollmessung 16 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus seit Reset Do 10.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 10.12. 09:43 → Do 17.12. 09:43 | 150,5 h | 168 h | 98 % (Obergrenze, Tag 7) | 59,1 % | −38,9 Pp | 17,5 h |
| Codex 5-h-Fenster | letzter Eintrag 11:15, dessen Fenster bis 12:00; danach kein Eintrag | – | 5 h | – | aktuell nicht messbar; letzter Eintrag 11:15: 23,0 % | – | altes Fenster 12:00 zurückgesetzt |
| Codex Woche | Mi 16.12. 07:00 → Mi 23.12. 07:00 | 9,2 h | 168 h | 5,5 % (linear) | 4,0 % (Eintrag 11:15) | −1,5 Pp | 158,8 h |
| agy Woche (Gemini 4 Hydrogen) | angezeigter Reset Mi 23.12. 16:09, wandert mit der Abfrage | nicht bestimmbar | 168 h | nicht bestimmbar | 0 % | – | angezeigt ca. 7 Tage |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 50,2 % (16.12., Datei 00:16).
- Tagesverbrauch: 59,1 % − 50,2 % = **8,9 Pp von 14 Pp** → **im Tagesbudget**, noch 5,1 Pp bis zur Grenze. Kein Sparbetrieb.
- Stundenwert 15:37: 59,1 % → bis 16:09 +0,0 Pp.
- Tempo seit 12:09 (58,8 %) → 16:09 (59,1 %): +0,3 Pp in ca. 4,0 h ≈ **0,07 Pp/h**.
- Tempo seit Tagesstart 00:16 (50,2 %) → 16:09 (59,1 %): +8,9 Pp in ca. 15,9 h ≈ **0,56 Pp/h**.
- Stundenplan (Ergänzung 10.12. 10:28, 14 Pp auf 07–22 Uhr ≈ 0,93 Pp/h): seit 07:00 ca. 9,2 h → Plan ca. 8,5 Pp; Tagesverbrauch 8,9 Pp liegt ca. 0,4 Pp darüber (nicht mehr als 2 Pp). Tempo seit 12:09 ca. 0,07 Pp/h liegt unter 1,5 Pp/h.
- Hochrechnung Tagesbudget 14 Pp (Rest 5,1 Pp): beim Tempo seit 12:09 (ca. 0,07 Pp/h) in ca. 68 h, beim Tagesdurchschnitt (ca. 0,56 Pp/h) in ca. 9,1 h (ca. Do 01:17). Beide Zeitpunkte liegen nach Mitternacht, das Tagesbudget wird heute bei diesem Tempo also nicht erreicht.
- Hochrechnung 75 % (Rest 15,9 Pp): beim Tempo seit 12:09 weit nach dem Reset; beim Tagesdurchschnitt in ca. 28 h, ebenfalls nach dem Reset Do 17.12. 09:43.
- Regel 6: 50 % bereits am Di 15.12. erreicht (vor Samstag 00:00), Stand jetzt 59,1 %. 90 % nicht erreicht.

## Bewertung
- **Grok-Plan:** 59,1 % ≤ Obergrenze 98 % → **im Rahmen**, Abstand −38,9 Pp.
- Tagesbudget: 8,9 von 14 Pp verbraucht. Seit 12:09 nur +0,3 Pp; die Mittagswarnung, das Tagesbudget könne heute Nachmittag erreicht werden, hat sich beim jetzigen Tempo nicht bestätigt.
- Aufteilung nach Bot diese Woche: **nicht messbar**. Der Nutzungsbericht konnte die Aufteilung nach Bot diesmal nicht liefern. Nicht geschätzt.
- Routinen: „Kontingent-Messung 4x täglich“ 3 % (≈ 28 Läufe/Woche), „Grok-Verbrauch stündlich prüfen“ 2 % (≈ 238/Woche), „Araor online für Freitag-APK“ 1 % (≈ 112/Woche), „Archiv-Runde team (alle 6 h)“ 1 % (≈ 21/Woche), „Unabhängige Kontingent-Kontrolle“ 1 % (≈ 21/Woche). Nicht aus Routinen: 90 %.
- Regel 3: kein laufender `codex exec`-Prozess → kein Verstoß (Grenze 3, nur 07–22 Uhr). Messung um 16:10, innerhalb 07–22 Uhr.
- Regel 5 Archiv: „Archiv-Runde team (alle 6 h)“ mit 1 % und ca. 21 Läufen/Woche. Ein 6-h-Takt sind ca. 28 Läufe/Woche. Nicht deutlich häufiger → kein Verstoß feststellbar.
- **Codex 5-h-Fenster:** letzter Eintrag 11:15 mit 23,0 %, Reset dieses Fensters 12:00. Das Fenster lief nicht voll. Stand danach nicht messbar, weil seit 11:15 keine Codex-Sitzung einen `rate_limits`-Eintrag geschrieben hat. Kein Hinweis, dass ein Fenster vollzulaufen droht.
- **Codex Woche:** 4,0 % laut Eintrag 11:15, 1,5 Pp unter linear 5,5 %. Reset Mi 23.12. 07:00.
- **agy:** 0 % verbraucht (100 % übrig). Angezeigter Reset Mi 23.12. 16:09; der Zeitpunkt liegt etwa 7 Tage nach der Abfrage, daher kein festes lineares Soll.

## Nicht messbar
- **Grok-Aufteilung nach Bot:** Nutzungsbericht konnte diese Woche nicht nach Bot aufteilen. Fehlt: diese Aufteilung im Bericht.
- **Codex 5-h-Fenster nach 12:00:** kein `rate_limits`-Eintrag seit 11:15. Fehlt: eine Codex-Sitzung nach 12:00.
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **agy lineares Soll:** angezeigter Reset wandert mit der Abfrage, solange nichts verbraucht ist. Fehlt: ein fester Zyklusbeginn.
- **Bezahlte APIs:** nur Log-/Skriptstände, kein Live-Zähler.
