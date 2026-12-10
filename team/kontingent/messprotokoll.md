# Kontingent-Messprotokoll – Epodarien

Eine Zeile je Kontingent und Messung. Lücke = Ist − Soll (negativ = hinter der Soll-Kurve, Kontingent ungenutzt). Alle Zeiten Europe/Berlin.

| Zeit | Kontingent | Ist (verbraucht) | Soll (linear) | Lücke (Pp) | Reset | Quelle |
|---|---|---|---|---|---|---|
| 08.12.2026 06:52 | Grok-Bot-Plan (Super-Plan, Wochenlimit, mit anderen Apps geteilt) | 47,8 % | 69,7 % | −21,9 | Do 10.12.2026 09:43 | Grok-Bot-Plan, vorab gemessen (übergeben) |
| 08.12.2026 06:53 | Codex (ChatGPT Plus) 5-h-Fenster | 5,0 % | 7,6 % | −2,6 | Di 08.12.2026 11:29 | `~/.codex/sessions/2026/12/08/rollout-2026-12-08T06-51-10-01a25434-b612-7b50-b782-96ab8a44b815.jsonl`, `rate_limits.primary` (used_percent 5.0, window 300 min, resets_at 1796725745), Eintrag 06:53:42 |
| 08.12.2026 06:53 | Codex (ChatGPT Plus) Wochenfenster | 16,0 % | 70,3 % | −54,3 | Do 10.12.2026 08:45 | gleiche Quelle, `rate_limits.secondary` (used_percent 16.0, window 10080 min, resets_at 1796888729); credits balance 0 |
| 08.12.2026 06:53 | agy / Antigravity Wochenlimit „Gemini Models“ (Gemini 4 Hydrogen) | 99,7 % (remaining_fraction 0,00304) | 10,7 % | +89,0 | Mo 14.12.2026 12:49 | `agy-abo usage --json`, bucket `gemini-weekly`, reset_time 2026-12-14T11:49:19Z |
| 08.12.2026 06:53 | agy Bildkontingent | nicht messbar | – | – | – | `agy usage` zeigt nur einen Bucket (Text-Woche). Indiz: Aufseher-Status Z. 913 (06:44): „agy-Bildkontingent erschöpft, HTTP 429, ~150 h“ |
| 08.12.2026 06:53 | Bezahlte API Nano Banana (Gemini API) | 28,13 $ geschätzt gesamt, davon Dez. 0,27 $ (Skript-Schätzung aus Token) | – | – | – | `/workspace/tools/nanobanana/kosten.csv` (398 Zeilen, letzter Eintrag 06:52); echtes Prepaid-Restguthaben nicht lokal ablesbar |
| 08.12.2026 06:53 | Bezahlte API ElevenLabs | nicht messbar | – | – | – | keine lokale Kosten-/Verbrauchslog-Datei gefunden |
| 08.12.2026 08:03 | Grok-Bot-Plan (Super-Plan, Wochenlimit, mit anderen Apps geteilt) | 78,2 % | 70,4 % | +7,8 | Do 10.12.2026 09:43 | CheckSubscriptionUsage 08:02; vorige Messung 06:52: 47,8 % |
| 08.12.2026 08:03 | Codex (ChatGPT Plus) 5-h-Fenster | 47,0 % | 31,3 % | +15,7 | Di 08.12.2026 11:29 | `~/.codex/sessions/2026/12/08/rollout-2026-12-08T07-38-34-01a25460-1b9f-7322-8bf6-a44c54386774.jsonl`, `rate_limits.primary` (used_percent 47.0, window 300 min, resets_at 1796725745), Eintrag 07:03:30Z = 08:03:30 |
| 08.12.2026 08:03 | Codex (ChatGPT Plus) Wochenfenster | 23,0 % | 71,0 % | −48,0 | Do 10.12.2026 08:45 | gleiche Quelle, `rate_limits.secondary` (used_percent 23.0, window 10080 min, resets_at 1796888729) |
| 08.12.2026 08:03 | agy / Antigravity Wochenlimit „Gemini Models“ (Gemini 4 Hydrogen) | 99,5 % (remaining_fraction 0,00507) | 11,4 % | +88,1 | Mo 14.12.2026 12:49 | `agy-abo usage --json`, bucket `gemini-weekly`, reset_time 2026-12-14T11:49:19Z |
| 08.12.2026 08:03 | agy Bildkontingent | nicht messbar | – | – | – | `agy-abo usage --json` zeigt nur den Bucket `gemini-weekly` |
| 08.12.2026 08:03 | Bezahlte API Nano Banana (Gemini API) | 28,13 $ geschätzt gesamt, davon Dez. 0,27 $ (Skript-Schätzung aus Token) | – | – | – | `/workspace/tools/nanobanana/kosten.csv` (398 Zeilen, letzter Eintrag 06:52, unverändert seit voriger Messung); Prepaid-Restguthaben nicht lokal ablesbar |
| 08.12.2026 08:03 | Bezahlte API ElevenLabs | nicht messbar | – | – | – | keine lokale Kosten-/Verbrauchslog-Datei |
| 10.12.2026 12:10 | Grok-Bot-Plan (Super-Plan, Wochenlimit, mit anderen Apps geteilt) | 22,5 % | 14 % (Obergrenze = min(14 % × 1 angefangener Kalendertag seit Reset Do 10.12. 09:43, 75 % bis So 13.12. 22:00)) | +8,5 | Do 17.12.2026 09:43 | CheckSubscriptionUsage 12:10; Tagesstart laut `grok_tagesstart.txt` 13,9 % → Tagesverbrauch 8,6 Pp von 14; Stundenwert 11:13: 13,9 % → Tempo ≈ 9,0 Pp/h |
| 10.12.2026 12:10 | Codex (ChatGPT Plus) 5-h-Fenster | 15,0 % | 31,9 % (linear) | −16,9 | Do 10.12.2026 15:35 | `~/.codex/sessions/2026/12/10/rollout-2026-12-10T11-31-55-01a25f82-764f-71b2-bcdc-4855ab33cb51.jsonl`, `rate_limits.primary` (used_percent 15.0, window 300 min, resets_at 1796913296), Eintrag 11:08:42Z = 12:08:42 |
| 10.12.2026 12:10 | Codex (ChatGPT Plus) Wochenfenster | 2,0 % | 0,9 % (linear) | +1,1 | Do 17.12.2026 10:35 | gleiche Quelle, `rate_limits.secondary` (used_percent 2.0, window 10080 min, resets_at 1797500096); credits balance 0 |
| 10.12.2026 12:10 | agy / Antigravity Wochenlimit „Gemini Models“ (Gemini 4 Hydrogen) | 99,5 % (remaining_fraction 0,00507) | 42,5 % (linear) | +57,0 | Mo 14.12.2026 12:49 | `agy-abo usage --json`, bucket `gemini-weekly`, reset_time 2026-12-14T11:49:19Z |
| 10.12.2026 12:10 | agy Bildkontingent | nicht messbar | – | – | – | `agy-abo usage --json` zeigt nur den Bucket `gemini-weekly` |
| 10.12.2026 12:10 | Bezahlte API Nano Banana (Gemini API) | 28,13 $ geschätzt gesamt, davon Dez. 0,27 $ (Skript-Schätzung aus Token) | – | – | – | `/workspace/tools/nanobanana/kosten.csv` (398 Zeilen, letzter Eintrag 08.12. 06:52, unverändert); Prepaid-Restguthaben nicht lokal ablesbar |
| 10.12.2026 12:10 | Bezahlte API ElevenLabs | nicht messbar | – | – | – | keine lokale Kosten-/Verbrauchslog-Datei |
