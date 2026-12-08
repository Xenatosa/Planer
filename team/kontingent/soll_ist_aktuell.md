# Kontingent Soll/Ist – aktueller Stand

**Stand:** Di 08.12.2026 08:03 Europe/Berlin · Epochen Kontingent
**Rechenweg:** Soll = verstrichene Zykluszeit / Zykluslänge (linear). Lücke = Ist − Soll. Zyklusbeginn = Reset − Fensterlänge (bei Codex aus `window_minutes` der CLI). Trend = Vergleich der Lücke mit der vorigen Messung (08.12. 06:52/06:53).

| Kontingent | Zyklus | verstrichen | Zykluslänge | Soll | Ist | Lücke | vorige Lücke | Trend | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 03.12. 09:43 → Do 10.12. 09:43 | 118,33 h | 168 h | 70,4 % | 78,2 % | +7,8 Pp | −21,9 Pp | +29,7 Pp (überholt) | 49,7 h |
| Codex 5-h-Fenster | Di 08.12. 06:29 → 11:29 | 1,57 h | 5 h | 31,3 % | 47,0 % | +15,7 Pp | −2,6 Pp | +18,3 Pp (überholt) | 3,4 h |
| Codex Woche | Do 03.12. 08:45 → Do 10.12. 08:45 | 119,30 h | 168 h | 71,0 % | 23,0 % | −48,0 Pp | −54,3 Pp | +6,3 Pp (Lücke kleiner) | 48,7 h |
| agy Woche (Gemini 4 Hydrogen) | Mo 07.12. 12:49 → Mo 14.12. 12:49 | 19,23 h | 168 h | 11,4 % | 99,5 % | +88,1 Pp | +89,0 Pp | −0,9 Pp | 148,8 h |

## Bewertung
- **Grok-Plan:** 78,2 % verbraucht, 21,8 % übrig. Seit 06:52 +30,4 Pp in 70 min (≈ 26 Pp/h). Hält dieses Tempo an, ist das Wochenlimit gegen **08:53** leer, rund 49 h vor dem Reset Do 10.12. 09:43. **Warnung: droht vor dem Reset leer zu laufen.**
- **Codex 5-h-Fenster:** 47 % nach 1,57 h (seit Fensterstart ≈ 30 Pp/h, seit 06:53 ≈ 36 Pp/h). Hochrechnung bis zum Reset 11:29: ≈ 150 %. Bei diesem Tempo voll gegen **09:30–09:50**. **Warnung: 5-h-Fenster droht vor seinem Reset voll zu laufen.** 08.12. 08:03 liefen 4 `codex exec`-Prozesse (p3/wt_d2, skins_dorfkarte/j5b, skins_dorfkarte/j6, spielbar/lanes2/wt_c).
- **Codex Woche:** 23 % verbraucht, 77 % frei bis Do 10.12. 08:45 → größtes freies Wochenkontingent. Lücke von −54,3 auf −48,0 Pp kleiner geworden. Bremse ist das 5-h-Fenster.
- **agy:** 0,5 % übrig, Reset erst Mo 14.12. 12:49. Keine neuen agy-Aufgaben bis dahin.

## Nicht messbar
- **agy Bildkontingent:** CLI zeigt nur `gemini-weekly`. Fehlt: eigene Anzeige für das Bildkontingent.
- **„Argon“-Cap:** gemessen ist das Wochenlimit der Gruppe „Gemini Models“ (Gemini 4 Hydrogen).
- **Nano Banana:** nur Skript-Schätzung (28,13 $ gesamt, unverändert). Fehlt: Stand des Prepaid-Guthabens beim Anbieter.
- **ElevenLabs:** kein lokaler Kostenstand. Fehlt: Abo-/Zeichenstand aus dem ElevenLabs-Konto.

## Vorschläge aus `team/producer/GESAMT_ARBEITSLISTE_v6.md` (für die ungenutzte Codex-Woche, erst nach dem 5-h-Reset 11:29 bzw. gedrosselt)
1. P1-08 (Z. 312) Startbildschirm/Altersabfrage: HUD-v5-Teile durch D2-Teile ersetzen → **Codex**
2. P2-04 (Z. 328) HUD-v5-Reste nach `_alt` (git mv), Referenzen auf D2 → **Codex** (nach P1-08)
3. P1-13 (Z. 317) EN-Delta: 80 Zeilen EN = DE prüfen, neue Keys ergänzen → **Codex** (Liste nennt agy, agy ist leer)
Hinweis: P1-06 (Abnahmeblatt) laut Aufseher erledigt (Commit 8a0356a), P2-15/P2-18/P2-19 in v6 erledigt → nicht vorgeschlagen.
