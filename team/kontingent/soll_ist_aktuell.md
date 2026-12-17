# Kontingent Soll/Ist – aktueller Stand

**Stand:** Do 17.12.2026 08:01 Europe/Berlin · Epochen Kontingent (Vollmessung 8 Uhr)
**Maßstab Grok:** Obergrenze = min(14 % × angefangene Kalendertage seit Reset, 75 % bis So 22:00, danach 100 %) laut `REGELN_2026-12-10.md`. Abstand = Ist − Obergrenze.
**Maßstab Codex/agy:** Soll linear = verstrichene Zykluszeit / Zykluslänge. Grok-Zyklus seit Reset Do 10.12.2026 09:43.

| Kontingent | Zyklus | verstrichen | Zykluslänge | Obergrenze / Soll | Ist | Abstand | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 10.12. 09:43 → Do 17.12. 09:43 | 166,3 h | 168 h | 100 % (Obergrenze, Do bis 09:43) | 64,3 % | −35,7 Pp | 1,7 h |
| Codex 5-h-Fenster | letzter Eintrag 16.12. 20:24, Fenster bis Do 17.12. 00:00 | – | 5 h | – | aktuell nicht messbar (letzter Eintrag 7,0 % vor Fenster-Reset) | – | – |
| Codex Woche | Mi 16.12. 07:00 → Mi 23.12. 07:00 | 25,0 h | 168 h | 14,9 % (linear) | 5,0 % | −9,9 Pp | 143,0 h |
| agy Woche (Gemini 4 Hydrogen) | angezeigter Reset Do 24.12. 08:00, wandert mit der Abfrage | nicht bestimmbar | 168 h | nicht bestimmbar | 0 % | – | angezeigt ca. 7 Tage |

## Grok-Tagesbudget
- Tagesstart laut `grok_tagesstart.txt`: 64,1 % (17.12., Datei 00:12).
- Tagesverbrauch: 64,3 % − 64,1 % = **0,2 Pp von 14 Pp** → **im Tagesbudget**, noch 13,8 Pp bis zur Grenze. Kein Sparbetrieb.
- Stundenwert 07:38: 64,3 % → bis 08:01 +0,0 Pp.
- Seit 16.12. 20:04 (60,5 %) → 08:01 (64,3 %): +3,8 Pp in ca. 12,0 h ≈ **0,32 Pp/h** (über Nacht, größtenteils vor Mitternacht: Tagesstart 00:12 lag schon bei 64,1 %).
- Tempo seit Tagesstart 00:12 (64,1 %) → 08:01 (64,3 %): +0,2 Pp in ca. 7,8 h ≈ **0,03 Pp/h**.
- Hochrechnung Tagesbudget 14 Pp (Rest 13,8 Pp): beim heutigen Tempo (ca. 0,03 Pp/h) weit nach dem Reset Do 17.12. 09:43; auch beim Nachttempo (ca. 0,32 Pp/h) erst in ca. 43 h.
- Hochrechnung 75 % (Rest 10,7 Pp): bei beiden Tempi nach dem Reset Do 17.12. 09:43.
- Regel 6: 50 % bereits am Di 15.12. erreicht (vor Samstag 00:00), Stand jetzt 64,3 %. 90 % nicht erreicht.

## Bewertung
- **Grok-Plan:** 64,3 % ≤ Obergrenze 100 % → **im Rahmen**, Abstand −35,7 Pp.
- Tagesbudget: 0,2 von 14 Pp verbraucht. Keine nahe Grenze.
- Aufteilung nach Bot diese Woche (Anteile am Grok-Bot-Verbrauch): New Bot 22 %, Epochen Kritiker 19 %, Epochen Arbeitsliste 16 %, Epochen Game Designer 9 %, Epochen Aufseher 6 %, übrige Bots 28 %.
- Routinen: „Kontingent-Messung 4x täglich“ 3 % (≈ 28 Läufe/Woche), „Archiv-Runde team (alle 6 h)“ 2 % (≈ 21/Woche), „Grok-Verbrauch stündlich prüfen“ 1 % (≈ 238/Woche), „Araor online für Freitag-APK“ 1 % (≈ 112/Woche), „Unabhängige Kontingent-Kontrolle“ 1 % (≈ 21/Woche), übrige Routinen 2 %. Nicht aus Routinen: 90 %.
- Regel 3: kein laufender `codex exec`-Prozess → kein Verstoß (Grenze 3, nur 07–22 Uhr). Messung um 08:01, innerhalb 07–22 Uhr.
- Regel 5 Archiv: „Archiv-Runde team (alle 6 h)“ mit 2 % und ca. 21 Läufen/Woche. Ein 6-h-Takt sind ca. 28 Läufe/Woche. Nicht deutlich häufiger → kein Verstoß feststellbar.
- **Codex 5-h-Fenster:** aktueller Stand nicht messbar. Der neueste Eintrag (16.12. 20:24) zeigt 7,0 % in einem Fenster, das am 17.12. 00:00 endete; seitdem gab es keine Codex-Sitzung. Kein Hinweis auf Volllaufen.
- **Codex Woche:** 5,0 %, 9,9 Pp unter linear 14,9 %. Reset Mi 23.12. 07:00.
- **agy:** 0 % verbraucht (100 % übrig). Angezeigter Reset Do 24.12. 08:00; der Zeitpunkt liegt etwa 7 Tage nach der Abfrage, daher kein festes lineares Soll.

## Nicht messbar
- **Codex 5-h-Fenster aktuell:** seit dem Fenster-Reset 17.12. 00:00 kein neuer `rate_limits`-Eintrag. Fehlt: eine Codex-Sitzung nach 00:00 oder eine andere Abfrage des aktuellen Fensters.
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **agy lineares Soll:** angezeigter Reset wandert mit der Abfrage, solange nichts verbraucht ist. Fehlt: ein fester Zyklusbeginn.
- **Bezahlte APIs:** nur Log-/Skriptstände, kein Live-Zähler.
