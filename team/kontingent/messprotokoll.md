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
