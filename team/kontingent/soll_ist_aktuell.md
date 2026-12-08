# Kontingent Soll/Ist – aktueller Stand

**Stand:** Di 08.12.2026 06:52–06:53 Europe/Berlin · Epochen Kontingent
**Rechenweg:** Soll = verstrichene Zykluszeit / Zykluslänge (linear). Lücke = Ist − Soll. Zyklusbeginn = Reset − Fensterlänge (bei Codex aus `window_minutes` der CLI).

| Kontingent | Zyklus | verstrichen | Zykluslänge | Soll | Ist | Lücke | Restzeit bis Reset |
|---|---|---|---|---|---|---|---|
| Grok-Bot-Plan (Woche) | Do 03.12. 09:43 → Do 10.12. 09:43 | 117,15 h | 168 h | 69,7 % | 47,8 % | −21,9 Pp | 50,9 h |
| Codex 5-h-Fenster | Di 08.12. 06:29 → 11:29 | 0,38 h | 5 h | 7,6 % | 5,0 % | −2,6 Pp | 4,6 h |
| Codex Woche | Do 03.12. 08:45 → Do 10.12. 08:45 | 118,11 h | 168 h | 70,3 % | 16,0 % | −54,3 Pp | 49,9 h |
| agy Woche (Gemini 4 Hydrogen) | Mo 07.12. 12:49 → Mo 14.12. 12:49 | 18,04 h | 168 h | 10,7 % | 99,7 % | +89,0 Pp | 150,0 h |

## Bewertung
- **Grok-Plan:** 52,2 % ungenutzt bis Do 10.12. 09:43.
- **Codex:** 84 % des Wochenlimits ungenutzt bis Do 10.12. 08:45 → größtes freies Kontingent.
- **agy:** praktisch aufgebraucht (0,3 % übrig), Reset erst Mo 14.12. 12:49. Keine neuen agy-Aufgaben bis dahin einplanen.
- Grok- und Codex-Woche laufen fast gleich (Reset 09:43 bzw. 08:45 am Do 10.12.).

## Nicht messbar
- **agy Bildkontingent:** CLI zeigt keinen eigenen Bild-Bucket. Fehlt: Anzeige/Quelle für das Bildkontingent (Aufseher 06:44 meldet erschöpft, 429, ~150 h → deckt sich mit dem Wochen-Reset).
- **„Argon“-Cap:** In `agy models` gibt es heute nur `gemini-4-hydrogen-*` (low/medium/high/xhigh); Argon wird nicht mehr gelistet. Gemessen ist das Wochenlimit der Gruppe „Gemini Models“.
- **Nano Banana:** nur Skript-Schätzung (28,13 $ gesamt). Fehlt: Stand des Prepaid-Guthabens beim Anbieter.
- **ElevenLabs:** kein lokaler Kostenstand. Fehlt: Abo-/Zeichenstand aus dem ElevenLabs-Konto.

## Vorschläge aus `team/producer/GESAMT_ARBEITSLISTE_v5.md` (für die ungenutzten Kontingente)
1. P1-08 (Z. 224) Startbildschirm/Altersabfrage: HUD-v5-Teile durch D2-Teile ersetzen → **Codex**
2. P2-04 (Z. 240) HUD-v5-Reste nach `_alt` (git mv), Referenzen auf D2 → **Codex** (nach P1-08)
3. P1-13 (Z. 229) EN-Delta: 80 Zeilen EN = DE prüfen, neue Keys ergänzen → **Codex** (Liste nennt agy, agy ist leer)
4. P2-14 (Z. 250) Lokalisierung: Screenreader-Labels DE/EN, Rest-Inventur → **Codex**
5. P2-12 (Z. 248) Offene alte PRs: Liste je PR gültig/überholt (Schließen nur nach Fabians Ja) → **Codex**
Hinweis: P1-06 (Abnahmeblatt) laut Aufseher 06:53 fertig (Commit 8a0356a), daher nicht vorgeschlagen.
