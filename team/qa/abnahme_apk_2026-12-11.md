# Abnahme-Testplan spielbare APK (Fr 11.12.2026)

- **Autor:** Epochen QA · **Stand:** Di 08.12.2026 (Frist 18:00 MEZ) · **Arbeitssprache:** Deutsch
- **Anpassung:** Di 08.12.2026 nach der Entscheidung von New Bot um 06:52 MEZ (fünf Punkte: APK-Quelle, Soll 18 Fenster, harte Schrift-Schwellen, Beenden-Dialog, NB-17-Fixrunde). Geändert sind nur die betroffenen Stellen.
- **Anpassung 2:** Di 08.12.2026 nach der Entscheidung von New Bot um 06:59 MEZ (Beenden-Dialog = F19, Soll 19 Fenster; bedingte Kampfansicht F20; Bestätigung der Schrift-Einteilung in 7.1). Geändert sind nur die betroffenen Stellen.
- **Prüfgegenstand:** Repo [Xenatosa/epodarien](https://github.com/Xenatosa/epodarien), Branch `ui/d2-basis-spielbar`, Draft-[PR #171](https://github.com/Xenatosa/epodarien/pull/171), geplanter Stand `22b1e30` („P4i: HUD-Seiten nach dem Dorf verteilt aufbauen“, 08.12.2026 06:44 MEZ). Der Plan wurde zuerst gegen `b9b1c46e` gelesen; am 08.12. um 06:44 MEZ kam `22b1e30` dazu, danach habe ich alle Fundstellen neu geprüft (geändert: `GameHud.cs`, `MenuD2Screens.cs`, `GameBootstrap.cs`, `VillageView.cs`, `D2HudCapture.cs`, ein PlayMode-Test). Branch kann bis 11.12. weiterlaufen: Abschnitt 12, L-14.
- **Rolle:** Das ist ein Testplan. QA gibt keine Abnahme und kein GO; das Ergebnis der Durchführung ist ein ausgefülltes Protokoll (Abschnitt 11). Die Entscheidung liegt bei New Bot und Fabian.
- **Arbeitsweise bei diesem Plan:** Nur gelesen. Code über `git fetch` in einen eigenen Worktree (`/workspace/wt_qa_apk`, detached), PR-Daten über `gh`. Nichts im Spiel-Repo gepusht, gemergt oder kommentiert. Kein Unity, kein Emulator, kein Gerät: **nichts in diesem Plan wurde auf einem Gerät ausgeführt.** Alle „erwartet“-Angaben stammen aus Code, Daten und GDD und sind bis zur Durchführung Annahmen.
- **Regel „Zahlen“:** Jede Zahl hat eine Fundstelle. Fehlt eine Zahl, steht dort „Wert aus Build ablesen und notieren“. Ausnahmen sind als **Auftragsvorgabe** oder **QA-Annahme** gekennzeichnet.
- **Fabians Regel (Optik):** „Wenn man es nicht sieht ist es mir egal … Optik ist alles.“ Sichtbares ist ein Befund. Unsichtbares (z. B. Logcat-Warnungen) kommt mit Messwert und Nahaufnahme/Logauszug auf die Ausnahmeliste.

## 0. Kurzfassung: was vorab wichtig ist

| # | Punkt | Wirkung auf den Termin Fr 11.12. |
|---|---|---|
| V-01 | **APK-Quelle entschieden (New Bot, 08.12.2026 06:52 MEZ):** Die APK wird **lokal auf Araor mit `ci/build-apk-local.ps1`** gebaut, wie bei c38 und c42. Das macht die **NB-17-Kette von New Bot**, sobald Araor online ist, **spätestens Do 10.12.2026 abends**. Einen Push auf `ci/self-hosted-all` gibt es nicht. CI baut für `ui/**` ohnehin keine APK (`android.yml`: `Epodarien-APK` nur auf `main` und `ci/self-hosted-all`). | Die APK kommt aus dem lokalen Araor-Build. Vorbedingung und Beleg (APK-Datei, Commit-SHA, Zeitstempel): 2.4 Punkt 8. Siehe 2.2. |
| V-02 | Letzter **vollständig grüner** Lauf auf dem Branch: `458a74d` (Run 47914460376, success). Danach `4f3433c` und `cef2a0a` abgebrochen, `b9b1c46` abgebrochen, `22b1e30` am 08.12. 06:48 MEZ noch nicht gelaufen. Die Autoren der letzten Commits schreiben selbst, dass Unity dort nicht lief (ENDE_P4F/G/H). | Für den Teststand fehlt ein belegter grüner Unity-Lauf. Vor dem 11.12. verlangen. |
| V-03 | **Soll sind 19 Fenster (F01 bis F19)** (Entscheidung New Bot, 08.12.2026 06:59 MEZ): Der geplante Beenden-Dialog zählt als **F19**. (Vorher: Soll 18, Entscheidung 06:52 MEZ.) Die 20 aus dem Auftrag sind die 20 Capture-Zustände von `D2HudCapture`, die 13 verschiedene Ansichten zeigen. Das ist eine Erklärung, kein Fehler und keine Lücke. **Bedingt:** Kommt die Kampfansicht für Level 1 rechtzeitig in den Build, ist sie das **20. Fenster (F20)** (FW-21). Dazu 6 im Code vorhandene, im Standardbuild nicht erreichbare (N1 bis N6). | Abschnitt 4.1. |
| V-04 | **Android-Zurück im Dorf: Ein Beenden-Dialog im D2-Stil wird fürs Spielbare gebaut** (Entscheidung New Bot, 08.12.2026 06:52 MEZ). Im gelesenen Stand `22b1e30` gibt es ihn noch nicht: Zurück im Dorf bewirkt nichts. In der Altersabfrage und im Ladebild wird Zurück gar nicht verarbeitet. | Die Erwartung ist jetzt der Dialog (AZ-05). Mit ihm ist der Fall bestanden; fehlt er in der APK, ist das ein Befund (Abschnitt 6). |
| V-05 | **Harte Schwellen (Entscheidung New Bot, 08.12.2026 06:52 MEZ): Fließtext ≥ 12 sp (36 Canvas-px), kompakte Labels und Auto-Size-Minimum ≥ 10 sp (30 Canvas-px).** Im Code liegen feste Größen ab 12 px und Auto-Size-Minima ab 8 px (Stellen in 7.1). | Alles darunter ist ein Befund, der **vor Freitag** behoben wird (TX-01, TX-10, Abschnitt 7). |
| V-06 | Es gibt **keine Kampfansicht**: Level 1 wird nach „Start“ in der Aufstellungsvorschau sofort simuliert, danach erscheint das Ergebnisfenster. | „FPS im Kampf“ aus `zielgeraet.md` ist nicht messbar. Siehe 8. |
| V-07 | Quest-Board öffnet auf dem Tab „Haupt“, die Hauptkette ist aber per `feature_main_quests=false` aus. Die aktive Tutorialquest liegt im Tab „Tutorial“. | Verwirrender erster Eindruck möglich; im Build prüfen (KA-08). |

Vollständige Liste der Auffälligkeiten aus dem Code: Abschnitt 12.

**Testfälle je Bereich (insgesamt 95):** Testumgebung 5, Kernablauf 16, Fenster 21, Dock-Tabs 9, Android-Zurück 23, Texte lesbar 10, Smoke und Stabilität 11. Die Fensterzahl: **Soll 19** (F01 bis F19, davon F19 der Beenden-Dialog); bedingt das 20. Fenster F20 (Kampfansicht Level 1, FW-21). Die 20 Capture-Zustände von `D2HudCapture` sind eine Erklärung, kein Fehler (V-03, Abschnitt 4.1). Dazu 6 im Code vorhandene, nicht erreichbare (N1 bis N6).

## 1. Grundlagen und Quellen

| Quelle | Pfad / Fundstelle | Verwendet für |
|---|---|---|
| Code und Daten | Branch `ui/d2-basis-spielbar` @ `22b1e30`; `Assets/_Project/Scripts/**`, `Assets/_Project/Data/CSV/*.csv`, `Assets/_Project/Fonts/Resources/ui_strings.csv` | Fenster, Buttons, Kosten, Belohnungen, Texte |
| PR #171 | Beschreibung (Tests Lauf `c10_7afcaa7`: EditMode 360/362, PlayMode 16/16, Capture `D2CAPTURE_DONE 8`); keine Kommentare | Stand, offene P4-Punkte |
| CI | `.github/workflows/android.yml`; `docs/ci/android-apk-windows.md` | Artefakt, Build-Weg |
| Zielgerät | `docs/qa/zielgeraet.md` (Lead Dev, 15.10.2026) | Geräte, Ladezeiten, 30 fps, 1 GB |
| Smoke-Vorlage | `docs/qa/smoke_checklist.md` (Stand GDD v1.6.13) | Struktur der Smoke-Schritte |
| GDD | `team/gdd/GDD_v1.7.17.md` (gültig; `FREIGABE_GDD_v1.7.17.md`): Kap. 0 (keine Bau-Timer), Kap. 21.1 (Schriftstufen, Emulator A/B, 48 dp Tippfläche), C.2.3 (`age_gate = neutral`, unbekanntes Alter = U18), Q.2.6 (Tutorial) | Regeln, Geräteklassen |
| UI-Vorgaben | `team/art/GUELTIG.md` (D2 „Obsidian & Glut“, Dock A „Dunkles Glas“ in D2-Tönung: braun, aktive Platte Glut-Orange, kein Blau); `team/art/ui-kit/menus_v3/vorlage_D2.md` (Palette, Touch-Ziele 120×120 px, Listenende-Padding 220 px) | Stil-Kriterium |
| Frühere QA | `docs/qa/BESTAND_P4.md` (07.12. 14:14, **veraltet**: nennt Ergebnisfenster und Quest-Liste als fehlend, der Code hat sie), `docs/perf/APK_GROESSE_STAND.md` (Messwerte Araor-AVD), `team/qa/pr_bestand_2026-12-03.md` | Abgleich |
| Vorlagen | `/workspace/codex_jobs/spielbar/p2/out/*.png` (Box-Pfad, nicht im Repo): `01_start_altersabfrage` bis `09c_quest_detail`, 13 Bilder 1080×2340 | Stil-Vergleich |

## 2. Testumgebung

### 2.1 Geräte und Emulatoren

Abnahmegrenze laut `zielgeraet.md`: Android 10 (API 29), 3 GB RAM, 720p. Die QA-Box hat kein Android-SDK; Emulator und Geräte stellt Dev UI/Araor bereit (GDD Kap. 21.1 „Ausführender“).

| ID | Gerät | Auflösung / Dichte | Android | Zweck | Quelle |
|---|---|---|---|---|---|
| G-A | Emulator A (kleines Display), x86_64 | 720×1600, `hw.lcd.density=320` (= 360 dp Breite) | API 30; zusätzlich ein Lauf API 29 | kleines Display, Mindest-Android | GDD 21.1 (Emulator A), `zielgeraet.md` |
| G-B | Emulator B (großes Display), x86_64 | 1080×2340, `hw.lcd.density=480` (= 360 dp Breite) | API 30 | großes Display, 1:1-Messung zur Referenz 1080 px | GDD 21.1 (Emulator B) |
| G-C | Physisches Referenzgerät, **3-GB-Variante**: Galaxy A21s (720×1600) oder Redmi Note 9 (1080×2340) | nativ | Android 10 und neuer | einzige Messung für Kaltstart < 15 s, 1 GB, FPS | `zielgeraet.md` |
| G-D | Optional: Emulator Android 14+ (API 34+) | wie A oder B | 14+ | nur Systemschrift „am größten“ | GDD 21.1 |

- Mindestens **G-A und G-B** im Kernablauf. G-C für die Messziele aus 2.3. Ohne G-C bleiben diese Ziele „offen“, nicht „bestanden“.
- Die APK-Build-Einstellung `minSdkVersion = 26` (`BuildScript.cs:89`) ist niedriger als die Abnahmegrenze API 29. Das ist nur eine Info; getestet wird ab API 29.
- Canvas: `CanvasScaler` 1080×1920, `matchWidthOrHeight = 0` (`GameHud.cs:147-150`, `HudD2Layout.cs:12`). Der Canvas ist immer 1080 breit. Auf G-B ist 1 Canvas-px = 1 Geräte-px. Bei 360 dp Breite (G-A und G-B) ist **1 Canvas-px = 1/3 dp**.
- Notch/Ausschnitt: Der Capture-Code prüft „mit Inset“ und „ohne Inset“. Auf G-B mit Cutout-Overlay wiederholen (Overlay-Name am AVD prüfen: `adb shell cmd overlay list | grep -i cutout`).

Gerätedaten je Lauf festhalten (Beleg in Protokoll):

```
adb shell getprop ro.build.version.release ; adb shell getprop ro.build.version.sdk
adb shell wm size ; adb shell wm density
adb shell getprop ro.product.model
```

### 2.2 APK beschaffen

| Weg | Befehl / Ort | Bedingung |
|---|---|---|
| **A. GitHub Actions** | Artefakt **`Epodarien-APK`** (`android.yml`, Job „Build Android APK“, Pfad `Builds/Android/*.apk`, Aufbewahrung 14 Tage). Holen: `gh run download <run-id> -R Xenatosa/epodarien -n Epodarien-APK -D apk` | Nur Läufe auf `main` oder `ci/self-hosted-all` und nur nach grünen Tests. Für `ui/d2-basis-spielbar` entsteht kein Artefakt. **Für diese Abnahme nicht vorgesehen** (Entscheidung New Bot, 08.12. 06:52 MEZ). |
| **B. Lokal auf Araor (entschieden)** | `ci/build-apk-local.ps1 -ProjectPath <Checkout> -OutputDirectory <Ordner>` → `Epodarien.apk` plus `apk_info.txt` (Felder: `APK`, `Commit` = erste 12 Stellen des Commits, `Groesse`, `SHA256`, `Signatur-Art`; `ci/build-apk-local.ps1:138-144`). Das Skript löscht alte APK und alte `apk_info.txt` vor dem Lauf (`:69-72`), damit kein alter Build als Ergebnis gilt | **Das ist die APK-Quelle für die Abnahme** (wie bei c38 und c42, NB-17-Kette von New Bot, spätestens Do 10.12. abends; sobald Araor online ist). Unity 6000.3.26f1 mit Android-Support. Standardbuild ARM64+x86_64 (für den x86_64-Emulator nötig, `docs/ci/android-apk-windows.md`). Nicht `-Development`. |
| **C. Merge-Weg** | Stand regulär nach `ci/self-hosted-all` bringen, dann Weg A (`docs/ci/android-apk-windows.md`, Abschnitt „APK-Job ohne Workflow-Änderung“) | **Entfällt:** Einen Push auf `ci/self-hosted-all` gibt es nicht (Entscheidung New Bot, 08.12. 06:52 MEZ). |

Größe der APK (Info, `APK_GROESSE_STAND.md`): 157,35 MB (ARM64+x86_64), 136,28 MB (ARM64-only). Abweichung > 10 % vom zuletzt gemessenen Wert als Hinweis notieren.

### 2.3 Messziele (Quellen)

| Ziel | Grenze | Quelle | Messort |
|---|---|---|---|
| „Lädt …“ im Emulator API 30 verschwindet | < 10 s | `zielgeraet.md` | G-A, G-B |
| Kaltstart bis Dorf sichtbar und „Lädt …“ weg | < 15 s | `zielgeraet.md` | nur G-C |
| Laden darf nie hängen | **hartes Limit 30 s = Blocker** | Auftragsvorgabe | alle |
| App-Speicher | < 1 GB | `zielgeraet.md` | nur G-C |
| Bildrate | 30 fps (dort „im Kampf“) | `zielgeraet.md` | nur G-C; Übertrag auf Dorf/Karte ist eine **QA-Annahme** |
| Dock-Reaktion | < 300 ms | Auftragsvorgabe | G-A, G-B |
| Tippfläche | D2: ≥ 120×120 px (Canvas); GDD: ≥ 48 dp (= 144 px bei 360 dp) | `vorlage_D2.md`, GDD 21.1 | G-A, G-B |
| Kontrast | ≥ 4,5 : 1 Text, ≥ 3 : 1 große Schrift/Komponenten | GDD 21.2 (WCAG 2.2 AA), Auftragsvorgabe | Screenshots |

Hinweis: Auf dem Araor-AVD (API 37, Dev-Build) wurde bis `[Bootstrap] Bereit` **17,48 s** gemessen (`APK_GROESSE_STAND.md`). Das liegt über den 10 s für API 30. Anderes AVD, anderer Build, aber ein Risiko für UM-/KA-01.

### 2.4 Vorbedingungen

1. APK-Stand und Commit festgelegt (Version auf dem Startbild = `1.0.0+` plus die ersten 12 Stellen des Commits, `docs/ci/android-apk-windows.md`).
2. Build ist **kein Development-Build** (sonst Debug-Overlay und FPS-Log). Der Standard in `android.yml` ist `development=false`.
3. Gerät: Flugmodus aus, Datum/Uhrzeit automatisch, Bildschirm-Auszeit lang, `adb shell settings put system show_touches 1` für Videobelege.
4. Vor jedem Lauf `adb logcat -c`; Logcat läuft mit (Befehl in 8).
5. **Frische Installation:** `adb uninstall com.epodarien.prototype` (Package-ID `BuildScript.cs:75`), dann `adb install Epodarien.apk`. Ein frisches Konto hat Startbestand laut Anhang A.
6. **Update:** `adb install -r` über einen älteren Stand desselben Signaturtyps (versionCode = Commit-Zeitstempel in Minuten, steigt mit dem Commit). Wechsel Debug-/Release-Signatur scheitert mit `INSTALL_FAILED_UPDATE_INCOMPATIBLE`; das ist dann ein Testumgebungsfehler, kein Spielbefund.
7. Startbestand und Startgebäude kommen aus den Daten, nicht aus dem Gedächtnis: Anhang A.
8. **APK-Quelle und Beleg (entschieden New Bot, 08.12.2026 06:52 MEZ):** Die APK wird lokal auf Araor mit `ci/build-apk-local.ps1` gebaut (NB-17-Kette, spätestens Do 10.12.2026 abends, sobald Araor online ist). Kein Push auf `ci/self-hosted-all`. Vor dem ersten Testfall müssen diese drei Belege im Protokoll stehen:

| Beleg | Woher | Im Protokoll eintragen |
|---|---|---|
| **APK-Datei** | Dateiname aus `apk_info.txt` (`APK: …`); SHA256 der Datei aus `apk_info.txt` mit dem selbst berechneten Wert vergleichen (`Get-FileHash -Algorithm SHA256 <APK>` bzw. `sha256sum <APK>`) | Dateiname, SHA256 |
| **Commit-SHA des Builds** | `apk_info.txt` (`Commit: …`, erste 12 Stellen) und `git -C <Checkout> rev-parse --short=12 HEAD`; beide müssen gleich sein; Versionszeile auf dem Startbild = `1.0.0+` plus diese 12 Stellen | Commit-SHA |
| **Zeitstempel** | `apk_info.txt` enthält **keinen** Zeitstempel (nur die fünf Felder oben). Zeitstempel = Änderungszeit der APK-Datei (`(Get-Item <APK>).LastWriteTime`); zusätzlich den Zeitpunkt aus dem Unity-Build-Log, falls vorhanden. In MEZ umrechnen | Datum und Uhrzeit in MEZ |

### 2.5 Testfälle Umgebung

| ID | Schritte | Erwartet | Bestanden-Kriterium (messbar) | Quelle |
|---|---|---|---|---|
| UM-01 | APK aus dem lokalen Araor-Build holen (2.2, Weg B), die drei Belege aus 2.4 Punkt 8 (APK-Datei, Commit-SHA, Zeitstempel) notieren, installieren | Installation ohne Fehler | `adb install` Exit-Code 0; Versionszeile auf dem Startbild = `1.0.0+` + erste 12 Stellen des Test-Commits; SHA256 im Protokoll; Commit in `apk_info.txt` = Commit des Checkouts = Startbild-Version; Zeitstempel des Builds eingetragen | `ci/build-apk-local.ps1`, `docs/ci/android-apk-windows.md` |
| UM-02 | Frischinstallation, App starten | Startbild erscheint (KA-01) | Prozess `com.epodarien.prototype` läuft 60 s ohne `FATAL EXCEPTION` im Logcat | `zielgeraet.md` |
| UM-03 | Update-Installation (`adb install -r`) über älteren Stand mit vorhandenem Spielstand | Spielstand bleibt, keine erneute Altersabfrage | Gebäudestufen und Ressourcen (Wert vor Update notieren) nach Update identisch (± Offline-Ertrag, siehe KA-15); Altersabfrage erscheint nicht | `GameBootstrap.cs:220-237` (lokale Altersgruppe) |
| UM-04 | Release-Charakter prüfen | Kein Debug-Overlay, keine Debug-Buttons | Auf Startbild, Dorf und allen Fenstern ist kein „Häuptlingsfeuer Stufe …“-Debugpanel und kein Reset-Knopf sichtbar (0 Treffer); `PrototypeDebugUI` ist nur mit `EPODARIEN_DEBUG` aktiv (`PrototypeDebugUI.cs:37`) | `BESTAND.md` (Dev-Build verdeckte die Altersabfrage) |
| UM-05 | Gerätedaten festhalten (2.1) | Daten vollständig | Alle fünf Werte aus 2.1 stehen im Protokoll | GDD 21.1 |

## 3. Kernablauf (nummerierte Testfälle)

Reihenfolge einhalten: Die Testfälle bauen aufeinander auf (frisches Konto, Anhang A). Fester Pfad, weil `building_levels.csv` und `BuildingManager.CanUpgrade` es verlangen: **ein Gebäude darf nicht höher sein als das Häuptlingsfeuer** (`BuildingManager.cs:59`), und die erste Tutorialquest q01 „Holzfäller auf Stufe 2“ braucht deshalb zuerst Feuer 2. Derselbe Pfad steht im Automatentest `CoreLoopE1PlaythroughTests` (`Tests/EditMode/`, Zeilen 31 bis 175). Der Automatentest ersetzt die Prüfung auf dem Gerät nicht.

**Messregeln für alle Ressourcenwerte**
- Werte vor und nach der Aktion per Screenshot (Dorf-HUD zeigt Nahrung/Holz/Stein im Lager-Fenster, Muscheln und Kristalle in der Top-Leiste). Zeitabstand Δt zwischen den beiden Screenshots notieren, möglichst ≤ 10 s.
- Die Produktion läuft weiter (Tick 1 s, `GameBootstrap.cs:335-337`). In der ersten Stunde gilt Faktor 4 (`early_production_mult=4`, `early_production_hours=1`, `game_config.csv` Zeilen 3-4). Erlaubte Abweichung je Rohstoff = Produktion in Δt: **Obergrenze Holz 75/h × 4 / 3600 = 0,083 je s, Nahrung 50/h × 4 / 3600 = 0,056 je s** (Basisraten Stufe 1 aus `building_levels.csv`: `bld_woodcutter_l1` 75, `bld_gatherer_l1` 50; Winter und Arbeitermangel senken nur). Nach Ausbau der Produktionsgebäude die neue Rate aus `building_levels.csv` nehmen.
- Kriterium „genau um die Kosten gesunken“ heißt: `Wert_vorher − Wert_nachher = Kosten − Ertrag(Δt)` mit `0 ≤ Ertrag ≤ Obergrenze × Δt`, auf ganze Einheiten gerundet. Bei Steinen und Gold ohne Produktionsgebäude (kein Steinbruch) ist der Ertrag 0; dann muss die Differenz **exakt** den Kosten entsprechen.
- Das HUD kürzt große Zahlen (`999,9M`, `AGENTS.md`). Unter 1000 muss die Anzeige die volle ganze Zahl sein.

| ID | Schritte | Erwartetes Ergebnis | Bestanden-Kriterium (messbar) | Fundstelle der Zahlen |
|---|---|---|---|---|
| **KA-01** | Frischinstallation, App aus dem Launcher starten, Stoppuhr oder `adb shell am start -W -n com.epodarien.prototype/<Aktivität>` (Aktivität per `cmd package resolve-activity --brief` ablesen) | Ladebild („Dorf wird aufgebaut …“ oder Start), dann Startbildschirm mit Key-Art und „Tippen zum Starten“ | (a) Startbild sichtbar nach **Wert aus Build ablesen und notieren**; nie über **30 s** (Auftragsvorgabe, sonst Blocker). (b) Logcat enthält `[Bootstrap] Bereit.` und **nicht** `GameDatabase fehlt`. (c) Auf G-A/G-B API 30: „Lädt …“ weg in < 10 s. (d) Auf G-C: Dorf erst nach Tippen, deshalb Kaltstart-Ziel (< 15 s) in KA-05 messen. | `zielgeraet.md`; `GameBootstrap.cs:165` |
| **KA-02** | Auf dem Startbild einmal tippen (Vollbild-Tipp oder Knopf „Tippen zum Starten“) | Altersabfrage erscheint | Altersabfrage nach **Wert aus Build ablesen und notieren** sichtbar; Startbild verschwindet; kein zweites Fenster darunter sichtbar; 1 Tipp genügt (0 weitere Tipps nötig); Wartezeit nie über 30 s (sonst Blocker B3) | `StartScreenView.cs:108,145`; `StartupFlow.cs` |
| **KA-03** | Altersabfrage prüfen, „18 oder älter“ tippen | Dorf wird aufgebaut, dann Dorf | Titel „Altersabfrage“, Text „Bitte wähle die Altersgruppe, die auf dich zutrifft.“, zwei Knöpfe „Unter 18“ und „18 oder älter“ (`ui_strings.csv`). Nach Tipp: Dorf-HUD sichtbar in **Wert ablesen**, ≤ 30 s. Nach Kaltstart (KA-15) erscheint die Altersabfrage **nicht** wieder. GDD: gespeichert wird nur die Gruppe, kein Datum (C.2.3). | `AgeGateDialog.cs:127-155`; GDD C.2.3 |
| **KA-04** | Zweite Frischinstallation, „Unter 18“ tippen | Dorf wie in KA-05, keine Fehlermeldung | Dorf-HUD erreicht; keine `Exception` im Logcat; Kernablauf bis KA-08 geht genauso. Unter 18 gilt für Angebote `offersAllowed=false` (`HudD2View.cs:370`); im Startbestand ist kein Angebotselement sichtbar. | `HudUnlockRules.cs`; GDD C.2.3 |
| **KA-05** | Dorf ansehen, Lager-Fenster öffnen | Startzustand aus Daten | Nahrung **400**, Holz **400**, Stein **250**, Gold/Muscheln **120** (`resources.csv`, `start_amount`); Kristalle **50** (`game_config.csv` `start_free_gems`); Stufe 1 bei Häuptlingsfeuer, Wohnhütte, Sammlerhütte, Holzfällerlager, Vorratshöhle, Muschelstrand (`buildings.csv` `start_level`); Steinbruch und Kriegerlager auf 0. Quest-Leiste zeigt „Holzfäller auf Stufe 2“ (`hud.d2.quest.title.q01`). Auf G-C: Kaltstart bis Dorf sichtbar **< 15 s** (`zielgeraet.md`). | `resources.csv`, `game_config.csv:12`, `buildings.csv` |
| **KA-06** | Häuptlingsfeuer im Dorf antippen → Gebäudepanel → „Ausbauen“ (Stufe 1→2) | Stufe 2 sofort, keine Bauzeit | Holz −**130**, Stein −**90**, Gold −**45**, Nahrung unverändert (je mit Δt-Regel); Anzeige „Stufe 2“. Keine Bauzeit-Anzeige (GDD Kap. 0: keine Bau-Timer). | `building_levels.csv` `bld_center_l2`: 0/130/90/45 |
| **KA-07** | Holzfällerlager antippen → „Ausbauen“ (1→2) | Stufe 2; Quest q01 abholbar | Nahrung −**25**, Holz −**15**, Stein −**10**; Questleiste zeigt Fortschritt 2/2 bzw. „Geschafft“ (`hud.d2.quest.done`). Vor KA-06 ist der Ausbau gesperrt mit Grund (Code-Text „Häuptlingsfeuer zu niedrig“, die UI kann anders formulieren; Text ablesen) als Gegenprobe. | `bld_woodcutter_l2`: 25/15/10; `BuildingManager.cs:59-60` |
| **KA-08** | Quest-Leiste tippen → Aufgaben-Board. Tab „Tutorial“ wählen → Quest q01 „Einsammeln“ | Belohnung gutgeschrieben, nächste Quest q02 aktiv | Nahrung **+150**, Holz **+200**, sonst keine Änderung (± Ertrag Δt); q01 erscheint als abgeschlossen; Quest-Leiste zeigt q02 „Sammlerhütte auf Stufe 2“. Prüfen: auf welchem Tab das Board öffnet (V-07) und ob die aktive Quest ohne Tabwechsel sichtbar ist. | `tutorial_quests.csv` q01: 150/200; `CoreFlowOverlays.cs:629-634` |
| **KA-09** | Weiterbauen und jeweils abholen: q02 Sammlerhütte 1→2; q03 Steinbruch **über FAB Bauen/Bau-Menü neu bauen** (0→1); q04 Wohnhütte 1→2; q05 Kriegerlager neu bauen (0→1) | Jede Stufe sofort; jede Quest nach Abholen weitergeschaltet | Kosten und Belohnungen exakt laut **Anhang A (Soll-Kontostand)** nach jedem Schritt, Δt-Regel. Gebäude erscheinen im Dorf; Steinbruch erscheint erst nach Bau (vorher Stufe 0). **Beobachtung Lagerkappe:** nach q05 liegt Nahrung rechnerisch bei 1020 über der Basiskappe 1000 (`resources.csv`); angezeigten Wert und Verhalten (Kappung oder Überlauf) **aus dem Build ablesen und notieren**. | `building_levels.csv`, `tutorial_quests.csv`, Anhang A |
| **KA-10** | Armee-Tab → Einheit „Keulenträger“ **4×** ausbilden | Bestand 4, Quest q06 abholbar | Je Einheit Nahrung −**60**, Holz −**15** (4 Stück: −240 / −60); Bestand „4“; Schleuderer bleibt gesperrt (Freischaltung Kampagne 2 und Kriegerlager 2); Quest q06 „4 Krieger ausbilden“ 4/4; Abholen **+200 Nahrung**. Armee-Obergrenze mit Kriegerlager Stufe 1 = 10 (`army_size_cap`). | `units.csv` `unit_club`; `building_levels.csv` `bld_barracks_l1`; `tutorial_quests.csv` q06 |
| **KA-11** | Karte-Tab → Level 1 „Rauch über dem Tal“ antippen → Level-Details prüfen → „Kämpfen“ → Aufstellungsvorschau → Start | Ergebnisfenster erscheint | Level-Details zeigen „Empfohlene Macht: **150**“, Belohnungen, Proviant-Kosten 0. Nach „Start“ erscheint das **Ergebnisfenster** nach **Wert aus Build ablesen und notieren**; es gibt keine Kampfansicht (V-06). Ohne Truppen ist der Kampf gesperrt mit „Stelle zuerst Truppen auf.“ (Gegenprobe vor KA-10). Kein Absturz, keine Exception. | `campaign_levels.csv` `e1_camp_01`; `ui_strings.csv` `map.reason.troops` |
| **KA-12** | Ergebnisfenster Sieg prüfen, Kontostand vergleichen, „Weiter“ | Sieg, Belohnungen angezeigt und gutgeschrieben, Held Gorm frei | Fenster-Titel „SIEG“ (Großschreibung durch den Code, `CoreFlowOverlays.cs:131`), **3 Sterne** (`star_conditions_de`: „Tutorial: 3★ garantiert“; der Automatentest prüft nur ≥ 1: bei 1 oder 2 Sternen Befund melden). Belohnungskacheln und Kontostand: Nahrung **+150**, Holz **+150**, Stein **+100**, Gold **+30**, Wissen **+10**, Heldenerfahrung **+20**, Kristalle **+10** (± Ertrag Δt; Lagerkappe beachten). **Anzeige = Gutschrift** für jede Kachel. Helden-Liste zeigt „Gorm Felsenfaust“ freigeschaltet (`unlocks hero_gorm`). Level 2 ist danach das nächste Level. | `campaign_levels.csv` `e1_camp_01` (150/150/100/30/10/20/10); `heroes.csv` `hero_gorm` |
| **KA-13** | Level 1 noch einmal kämpfen (Karte → Level 1 → Kämpfen → Start) | Wiederholung mit 30 % Beute | Ergebnisfenster zeigt „WIEDERHOLUNG · 30% BEUTE“; Gutschrift je Posten = Betrag × 30 / 100, ganzzahlig abgeschnitten: Nahrung **+45**, Holz **+45**, Stein **+30**, Gold **+9**, Wissen **+3**, Heldenerfahrung **+6**, Kristalle **+3** (Rechenweg wie im Automatentest, `CoreLoopE1PlaythroughTests.cs:89-94`; dort belegt nur für Nahrung und Kristalle, für die übrigen Posten gilt dieselbe Regel als **Annahme**, Abweichung ablesen und melden). Beststerne sinken nicht. Level 2 bleibt Folgelevel. | `game_config.csv:10` `repeat_loot_pct=30`; `ui_strings.csv` `battle.result.repeat_loot` |
| **KA-14** | Quest q07 „Mission 1 gewinnen“ abholen | Belohnung gutgeschrieben | Holz **+200**, Stein **+150**, Kristalle **+20** (± Ertrag Δt) | `tutorial_quests.csv` q07 |
| **KA-15** | Zustand notieren (alle Gebäudestufen, alle Ressourcen, Armee-Bestand, Questnummer aktiv, Kampagnenfortschritt, Gorm frei). Home-Taste (App geht in den Hintergrund und speichert), 10 s warten, App aus dem Task-Switcher wischen, neu starten, bis Dorf | Spielstand erhalten | Nach dem Kaltstart: Gebäudestufen **identisch**, Armee-Bestand identisch, aktive Quest und Quest-Status identisch, Kampagne: Level 1 geschafft, Level 2 offen, Gorm frei. Ressourcen = notierter Wert **plus** Offline-Ertrag für die Pause; der Ertrag ≤ Rate × Pausenzeit, höchstens 12 h (`offline_max_hours=12`). Altersabfrage erscheint nicht. Kaltstart-Zeit notieren. | `GameBootstrap.cs:340-341` (Speichern bei Pause), `game_config.csv:8` |
| **KA-16** | Eine Aktion ausführen (z. B. Gebäude ausbauen), **≥ 31 s** warten (Autosave 30 s), dann hart beenden: `adb shell am force-stop com.epodarien.prototype`, neu starten | Letzter Autosave erhalten | Die Aktion ist nach dem Neustart vorhanden (Gebäudestufe um 1 höher, Kosten abgezogen). Ohne die 31 s Wartezeit darf bis zu 30 s Fortschritt fehlen; das ist kein Befund, sondern die dokumentierte Grenze. | `GameBootstrap.cs:335-337` |

**Nicht Teil des Kernablaufs, bewusst nicht erfunden:** Held aufwerten. Der Plan „spielbar v1“ nennt es (`/workspace/codex_jobs/spielbar/PLAN_SPIELBAR.md`, Punkt 7), aber nach Level 1 stehen nur 20 Heldenerfahrung bereit und L1→L2 kostet 80 XP und 60 Gold (`hero_levels.csv`). Das Held-Detail wird in FW-09 nur als Fenster geprüft. Siehe Abschnitt 12 (L-05).

**Niederlage-Fenster:** Es gibt keinen Debug-Weg im Release-APK, eine Niederlage zu erzwingen. Versuch: Level 2 („Hungrige Nachbarn“, empfohlene Macht 200) mit möglichst kleiner Armee kämpfen. Ergibt der Kampf einen Sieg, bleibt FW-14 für „Niederlage“ **nicht geprüft** und wird als Lücke protokolliert.

## 4. Fenster

### 4.1 Gefundene Fenster (Bestandsaufnahme aus dem Code)

**Soll: 19 Fenster (F01 bis F19)** (Entscheidung New Bot, 08.12.2026 06:59 MEZ): Der geplante Beenden-Dialog zählt als **F19** (F01 bis F18 wie bisher, siehe Tabelle). Vorher galt Soll 18 (Entscheidung 06:52 MEZ). Im D2-Pfad des Standard-APK sind F01 bis F18 erreichbar, davon F17 nur bedingt; **F19** wird fürs Spielbare gebaut und ist im gelesenen Stand `22b1e30` noch nicht vorhanden. **Bedingt F20:** Kommt die Kampfansicht für Level 1 rechtzeitig in den Build, ist sie das 20. Fenster (FW-21). Dazu 6 im Code vorhandene, aber im Standardbuild nicht erreichbare (N1 bis N6). **Erklärung zur Zahl 20 aus dem Auftrag:** Sie stammt aus `D2HudCapture` (`Assets/_Project/Scripts/Editor/D2HudCapture.cs:173-192`): 20 Capture-Zustände, die nur **13 verschiedene Ansichten** zeigen (Dorf 3×, Quest-Board 2×, Quest-Detail 2×, Ergebnis 3×, Ausbauen 2×). Ein Capture-Zustand ist ein Bild, kein Fenster; deshalb sind es 20 Bilder für weniger Fenster. Das ist eine Erklärung, kein Fehler und keine Lücke. Der Beenden-Dialog ist jetzt als F19 gezählt (L-22 geschlossen). Es gibt eine einzige Szene `Boot` (wird zur Build-Zeit von `SceneSetup.cs:14` erzeugt, **nicht im Repo**; `ProjectSettings/` enthält nur `ProjectVersion.txt`, die Einstellungen setzt `BuildScript.cs`). Prefabs gibt es keine; alle Fenster werden zur Laufzeit in C# gebaut.

Die „Fenster“-Definition hier: eigene Ansicht, Overlay, Panel, Sheet oder Meldung, die der Spieler auf dem echten Spielpfad sieht. Dock-Tabs sind Navigation, keine Fenster (Abschnitt 5). Zustände eines Fensters (Sieg/Niederlage/Wiederholung, Quest-Tabs) zählen als ein Fenster.

| Nr | Fenster | Fundstelle im Code | Echter Spielpfad | Schließen-Element im Code | Capture-Zustand |
|---|---|---|---|---|---|
| F01 | Ladebildschirm („Dorf wird aufgebaut …“, bei Fehler `LoadError`) | `GameHud.cs:263` `ShowStartupLoading` (`loadingBackdrop`, `legacyLoading`) | Appstart, nach Altersabfrage | schließt selbst; kein Knopf | kein Capture |
| F02 | Startbildschirm (Key-Art Epoche 1, „Tippen zum Starten“, Versionszeile) | `StartScreenView.cs:10` | nach dem Laden | Tipp auf Vollbild oder `StartButton` (Weiterleitung, kein Schließen) | `d2_start` |
| F03 | Altersabfrage | `AgeGateDialog.cs:13` (`RootName "AgeGate"`) | nach F02, solange keine Altersgruppe gespeichert | keine; Auswahl „Unter 18“ / „18 oder älter“ (`:154-155`) | `d2_alter` |
| F04 | Dorf mit Dorf-HUD v7.3b: Top-Leiste (Kristalle, Wissen, Muscheln, Plus, Kiste, Post, Mehr), Level-Badge, Quest-Leiste, Seitenknöpfe, Bauen-Knopf, Dock A | `HudD2View.cs:13` (Chrome), `VillageView.cs` (Dorfwelt) | nach F03 | – (Hauptansicht) | `d2_dorf_notch`, `d2_dorf_ohne_inset`, `d2_dorf_grosse_zahlen` |
| F05 | Lager-Fenster (Ressourcen-Sheet „Lager“, Kapazitäten) | `HudD2View.cs:400` `BuildResourceSheet` | Dorf → Kiste oder Kristall-Pille | Tipp auf Scrim `ResourceSheetScrim` (`:402-407`); **kein X-Knopf** | kein Capture |
| F06 | Gebäudepanel „Ausbauen“ (Stufe, Wert, Voraussetzung, Kosten, Aktion) | `MenuD2Screens.cs:236` `OpenBuildingPanel`, Panel `:550` | Dorf → Gebäude antippen | `Close` (`:550`) | `d2_ausbauen`, `d2_ausbauen_gesperrt` |
| F07 | Bauen (Bau-Menü mit Filter-Chips, Gebäudekarten, Kosten, Status) | `MenuD2Screens.cs:277` `CreateBuildPage`, `HudPage.Build` | Dorf → Bauen-Knopf | `Back` und `Close` im Kopf (`:477-482`) → Dorf | `d2_bauen` |
| F08 | Helden-Liste (Suche, Seltenheits-/Klassen-/Sortier-Chips, Karten) | `MenuD2Screens.cs:370` `CreateHeroesPage` | Dock „Helden“ | `Back` und `Close` im Kopf → Dorf | `d2_tab_helden` |
| F09 | Helden-Detail (Kopf, 10 Ausrüstungsslots, Reiter, Werte, Upgrade) | `HeroDetailScreen.cs:244` | Helden-Liste → Karte antippen | `Back` (`:380`) → Liste | `d2_helden_detail` |
| F10 | Armee (Ressourcenleiste, Klassenfilter, Suche, Einheitenkarten, „Ausbilden“) | `MenuD2Screens.cs:312` `CreateArmyPage` | Dock „Armee“ | Kopf wie F07/F08; im Build ablesen | `d2_tab_armee` |
| F11 | Karte/Kampagne (D2-Kopf mit Zurück, Weltkarte mit Stationen, Level 1 `Station_st_e1_l01`) | `MapPageLayout.cs:17`; Kopf `GameHud.cs` `BuildD2MapHeader` | Dock „Karte“ | `Back` im D2-Kopf → Dorf | `d2_tab_karte` |
| F12 | Level-Details (Titel „Level {0}“, Empfohlene Macht, Belohnungen, „Kämpfen“, Grund bei Sperre) | `MapPageLayout.cs:186` `StationDetailsOverlay` | Karte → Station antippen | `Close` („Schließen“) und Tipp auf den Hintergrund (`:191-218`) | kein eigener Capture |
| F13 | Aufstellungsvorschau (Feldherr, Blöcke, „Start“, „Zurück“) und General-Knopf unten rechts | `BattleFormationPreviewPanel.cs:40`; `Battle/BattleGeneralButton.cs:11` | F12 → „Kämpfen“ | Knopf „Zurück“ (`onBack`) → Karte | kein Capture |
| F14 | Kampf-Ergebnis (Sieg, Niederlage, Wiederholung; Sterne, Belohnungskacheln, Truppen-Zeilen, „Weiter“/„Zur Armee“, „Nochmal“) | `CoreFlowOverlays.cs:16` `BattleResultWindow` | nach „Start“ in F13 | Aktionsknöpfe; kein X | `d2_ergebnis_sieg`, `d2_ergebnis_niederlage`, `d2_ergebnis_wiederholung` |
| F15 | Aufgaben-Board (Titel „AUFGABEN“, 7 Tabs Tutorial/Haupt/Neben/Täglich/Woche/Erfolge/Event, Listen, „Alle einsammeln“) | `CoreFlowOverlays.cs:411` `QuestBoardWindow` | Dorf → Quest-Leiste | `CloseButton` (Pfeil) | `d2_quests`, `d2_quests_tutorial` |
| F16 | Quest-Detail (Beschreibung, Ziele, Fortschritt, Belohnungskacheln, Aktion „Einsammeln“) | `CoreFlowOverlays.cs:588` `detailPage` | F15 → Quest antippen | `CloseButton` → zurück zur Liste | `d2_quest_detail`, `d2_quest_detail_tutorial` |
| F17 | Epochenübergang-Dialog („Später“/„Bestätigen“) | `GameHud.cs:2534` `BuildEpochDialog` | **nur** wenn `Campaign.CanAscend` (Ende Epoche 1), auch über Karte (`MapPageLayout.cs:692,941,989`) | `Later` → `CloseEpochDialog` | kein Capture |
| F18 | Meldung (Toast, 2,8 s sichtbar, `GameHud.cs:2851-2856`); trägt 7 „folgt bald“-Hinweise: Post, Mehr, Shop, Wettkampf, Events, Gilde, Inventar | `GameHud.cs:1348` `BuildToast`; `HudD2View.cs:256-259,344-348,735-736` | Dock „Gilde“/„Inventar“, Kiste-Nachbarn Post/Mehr, Seitenknöpfe | verschwindet nach 2,8 s | `d2_folgt_bald` |
| F19 | **Beenden-Dialog** (D2-Stil; Titel, Text, „Abbrechen“, „Beenden“ bzw. Beschriftungen aus dem Build) | **Geplant, noch nicht im Code** (gelesener Stand `22b1e30`): Zurück im Dorf bewirkt dort nichts (`GameHud.cs:656-693`) | Dorf (F04) → Android-Zurück | „Abbrechen“ oder erneut Zurück schließt (AZ-21); „Beenden“ beendet die App (AZ-22) | kein Capture |
| F20 | **Kampfansicht Level 1**, **bedingt**: nur wenn sie rechtzeitig in den Build kommt | **Nicht im gelesenen Code**: Level 1 wird nach „Start“ in der Aufstellungsvorschau sofort simuliert, danach erscheint das Ergebnisfenster (V-06) | Aufstellungsvorschau (F13) → „Start“ → Kampfansicht → Ergebnisfenster (F14); genauer Ablauf aus dem Build ablesen | aus dem Build ablesen | kein Capture |

**Im Standardbuild nicht erreichbar (im Code vorhanden, in FW-19 gegengeprüft):**

| Nr | Fenster | Fundstelle | Warum nicht erreichbar |
|---|---|---|---|
| N1 | Rechtliches-Infopanel (Start) | `StartScreenView.cs:272` `ShowInfo` | Einstieg erscheint nur bei konfigurierter AGB-/Datenschutz-URL; in `game_config.csv` (Zeilen 60-62) sind alle drei URLs leer |
| N2 | Einstellungen-Panel (Start) | `StartScreenView.cs:149,217` | `ui.start_screen.settings.enabled=false` und kein `SettingsPanel` vorhanden |
| N3 | Ruka-Splash | `GameHud.cs:1867` `BuildRukaSplash`, Auslöser `:1862` | Auslöser sitzt in `FillHeroes` (altes Helden-Listenlayout), das im D2-Pfad nicht aufgerufen wird |
| N4 | Alter Quest-Dialog | `GameHud.cs:2219` `BuildQuestDialog` | `OnQuestAction` öffnet das Board, sobald es existiert (`:2202-2210`) |
| N5 | Status-Detail (Saison/Hunger) | `GameHud.cs:860` `BuildStatusDetail`, nur aus `BuildBar` | `BuildBar` nur mit `EPODARIEN_UI_LEGACY` |
| N6 | Debug-Overlay | `PrototypeDebugUI.cs:37` | nur mit `EPODARIEN_DEBUG` (Development-Build) |

### 4.2 Gemeinsame Prüfpunkte je Fenster (A bis F)

Jeder Fenster-Testfall FW-xx ist **bestanden**, wenn alle anwendbaren Punkte erfüllt sind. In der Bemerkung steht der Buchstabe des gescheiterten Punkts.

| Punkt | Prüfung | Messbares Kriterium |
|---|---|---|
| A | Öffnet | Auf dem Pfad aus 4.1 erscheint das Fenster vollständig; Kopf/Titel-Text laut `ui_strings.csv`; ohne Exception im Logcat. Öffnungszeit bei Dock-Wechsel: siehe Abschnitt 5 |
| B | Schließen per Schließen-Element (X, Zurück-Pfeil, Scrim oder Aktionsknopf, je nach Spalte „Schließen-Element“) | Genau 1 Tipp führt in den dokumentierten Zielzustand; Fenster danach vollständig weg (0 Restelemente sichtbar) |
| C | Schließen per Android-Zurück | Verhalten wie in Abschnitt 6 (AZ-xx) |
| D | Kein Überlappen | Kein Element verdeckt ein anderes (Text über Text, Knopf über Knopf, Fenster über Dock, Toast über Pflichtinhalt). Prüfen auf G-A und G-B, Hoch- und Normalzustand |
| E | Nichts abgeschnitten | Jeder Text komplett lesbar (kein Ende „…“ auf Pflichttext, kein halber Buchstabe); nichts ragt über Display-Rand, Safe Area oder unter das Dock; das letzte Listenelement liegt vollständig über dem Dock (Vorgabe Listenende-Padding **220 px**, `vorlage_D2.md`) |
| F | Stil D2 „Obsidian & Glut“ | Palette `vorlage_D2.md` (Panel #2C201A→#120D0B, Bronze #C98A4A, Glut #FF8A2A, Text #F3E7CF); **kein Blau, keine Holz-/Cremekacheln, keine Elemente mit Präfix `hud_c_`** (gestrichenes HUD v5, `GUELTIG.md`); Dock Glut-Orange aktiv. Screenshot neben die Vorlage legen (Vorlagen aus Abschnitt 1, soweit vorhanden) |

### 4.3 Testfälle Fenster

Pro Fenster ein Testfall; alle Punkte A bis F, soweit unten nichts anderes steht. „Sichtprüfung“ nennt, was zusätzlich zu den gemeinsamen Punkten sichtbar sein muss.

| ID | Fenster | Anwendbar | Zusätzliche Sichtprüfung (Quelle) |
|---|---|---|---|
| FW-01 | F01 Ladebild | A, D, E, F (B, C: nicht vorgesehen) | Text „Dorf wird aufgebaut …“ (`ui.loading.village`); verschwindet von selbst; bei erzwungenem Fehler (nicht erzeugbar im Release) steht stattdessen `LoadError`. Dauer siehe KA-01 |
| FW-02 | F02 Start | A, D, E, F | „Tippen zum Starten“, Versionszeile „Version “ plus `Application.version` (Wert ablesen und im Protokoll festhalten, `StartScreenView.cs:166`), Key-Art Epoche 1 ohne Verzerrung. **Befundverdacht:** Knöpfe nutzen Sprite-Präfix `hud_c_` (`StartScreenView.cs:145,156,232`) und Kartenfarbe `InfoInk`: Optik gegen D2 prüfen (Punkt F). `BESTAND_P4.md` nennt: „noch nicht in P3-Captures“ |
| FW-03 | F03 Altersabfrage | A, D, E, F (B: Auswahl statt Schließen) | Titel „Altersabfrage“, Prompt, Grund „Damit wir Käufe und Inhalte passend zu deinem Alter einstellen.“, zwei Knöpfe. **Auffällig:** „18 oder älter“ ist Primärknopf (Glut), „Unter 18“ Sekundärknopf (`AgeGateDialog.cs:154-155`); GDD hat `age_gate = neutral` (C.2.3). Bewertung Law/Design, nicht QA (12-05) |
| FW-04 | F04 Dorf | A, D, E, F | Alle Elemente aus 4.1 vorhanden und lesbar; Quest-Leiste zeigt Titel, Hinweis, Fortschrittszahl und Balken; Seitenknöpfe laut Sichtbarkeitsregel (Shop erst ab Feuer 6, `unlock.hud_dock_shop`; Wettkampf und Events im Startzustand sichtbar: **am Build ablesen**); kein Element unter der Statusleiste/Notch (G-B mit Cutout); große Zahlen gekürzt (`999,9M`) ohne Abschneiden |
| FW-05 | F05 Lager | A, B (Scrim), D, E, F | Titel „Lager“; Zeilen Nahrung, Holz, Stein mit Menge, Kapazität „Lagerkapazität {0}“ und Balken; Werte = Werte im Lager laut KA-05; Schließen nur per Scrim-Tipp oder Zurück (kein X: **Befundverdacht**, wenn ein X erwartet wird, Entscheidung Design) |
| FW-06 | F06 Gebäudepanel | A, B, D, E, F | Gebäudename, „Stufe“, Effekt vorher/nachher, Voraussetzung, Kosten je Posten (zeigt Rot/Fehlt bei zu wenig), Aktionsknopf „Auf St. {0}“; gesperrter Zustand zeigt Grund; Kosten = `building_levels.csv` (z. B. Holzfällerlager 2: 25/15/10) |
| FW-07 | F07 Bauen | A, B, D, E, F | Titel „Bauen“, Untertitel „… Aufbau sofort, nur Rohstoffe“ (`d2.build_sub_fmt`), Start-Filter „Wirtschaft“ (`ENDE_P4D.md`), Gebäudekarten mit Bild, Stufe, Effekt, 4 Kostenzellen, Status; Forschung deaktiviert. **Befundverdacht:** `BESTAND_P4.md` nennt Abweichung zur Vorlage `03_bauen.png` (Raster statt Liste), Stand seit P4d geändert: erneut vergleichen. Letzte Karte nicht vom Dock verdeckt |
| FW-08 | F08 Helden-Liste | A, B, D, E, F | Chips R/SR/SSR (Kontrast, `ENDE_P4H.md`), Suchfeld, Sortierung, Karten mit Porträt, Name, Stufe, Macht; Gorm erst nach KA-12 freigeschaltet, Ruka gesperrt; Zähler stimmt zur Kartenzahl |
| FW-09 | F09 Helden-Detail | A, B, D, E, F | 10 benannte Ausrüstungsslots, Reiter (Textreiter `HeroTab_i`), Werte und Fähigkeiten, Upgrade-Knopf mit Kosten/Sperre. Level und Macht gleich wie in der Liste (`ENDE_P4A.md`, gemeinsame Quelle). Quelle der Vorlage: `06_helden_detail.png` |
| FW-10 | F10 Armee | A, B, D, E, F | Einheiten Keulenträger, Speerjäger sichtbar, Schleuderer gesperrt; Kosten je Einheit 60/15 bzw. 50/25 (`units.csv`); „Ausbilden“; Bestand. **Auffällig:** Texte „Truppen / Aufstellung / Konter“ existieren als Schlüssel (`UiStrings.cs:336-338`), die Reiter sind im Code nicht gebaut; erwartet ist Seite ohne Reiter |
| FW-11 | F11 Karte | A, B, D, E, F | Titel „Karte“, Stationen, Level 1 als aktuell, später gesperrt; Dock sichtbar; **kein leerer Streifen** über dem Dock (PR-Body: „Kartenviewport mit leerem Streifen über dem Dock“ offen) |
| FW-12 | F12 Level-Details | A, B (Close und Hintergrund), D, E, F | „Level 1“, „Empfohlene Macht: 150“, Belohnungsliste (150/150/100/30/10/20/10), „Kämpfen“; bei Sperre Grund (`map.reason.*`) |
| FW-13 | F13 Aufstellung | A, B (Zurück-Knopf), D, E, F | Feldherr-Überschrift, Blöcke (leer = „Leer“), Knöpfe Start/Zurück, General-Knopf (unten rechts; Größe und Lage ablesen); **General-Knopf darf nach „Zurück“, Tabwechsel oder Ergebnis nicht stehen bleiben** (`MapPageLayout.cs:289-300` räumt auf; Sichtprüfung) |
| FW-14 | F14 Ergebnis | A, B (Aktionsknöpfe), D, E, F, je Zustand | Sieg: Titel „SIEG“, Sterne, Belohnungskacheln (7), „Weiter“, „Nochmal“. Wiederholung: Zeile „WIEDERHOLUNG · 30% BEUTE“. Niederlage: Titel „NIEDERLAGE“, Überschrift „Stärke deine Truppen“, Text „Stelle deine Armee neu auf und versuche es erneut.“, Knöpfe „Zur Armee“ und „Nochmal“ (nur wenn erzeugbar, sonst Lücke). Kopfzeile „TRUPPEN · EINGESETZT / GEFALLEN / ÜBERLEBT“, je Einheit „{Name} · eingesetzt n · gefallen n · überlebt n“, Zahlen summieren zur eingesetzten Armee; Panel nicht größer als Display (Höhe bis 1540 px) |
| FW-15 | F15 Board | A, B, D, E, F | 7 Tabs mit Icon und Label (Tab-Label bis 14 px verkleinert, `CoreFlowOverlays.cs:549-551`: Lesbarkeit prüfen); aktiver Tab mit Glut-Unterstrich; Tabs Haupt/Neben/Täglich/Woche sind laut Config leer (`feature_*_quests=false`): leerer Zustand sinnvoll dargestellt? „Alle einsammeln“ mit Zähler |
| FW-16 | F16 Quest-Detail | A, B, D, E, F | Titel, Beschreibung, Ziele, Fortschritt, Belohnungskacheln, Aktionsknopf (Abholen oder gesperrt); Belohnung = `tutorial_quests.csv` |
| FW-17 | F17 Epochenübergang | A, B, D, E, F, **nur bedingt** | Wird erst nach Epoche 1 erreicht. Im Abnahmestand voraussichtlich nicht erreichbar: dann „nicht prüfbar“ protokollieren (kein Fehler). Wenn erreichbar: „Später“ schließt, „Bestätigen“ führt Aufstieg aus |
| FW-18 | F18 Meldung | A, D, E, F; B = Selbstschluss | Alle 7 Texte erscheinen: „Nachrichten folgen bald.“, „Weitere Funktionen folgen bald.“, „Der Shop folgt bald.“, „Der Wettkampf folgt bald.“, „Events folgen bald.“, „Die Gilde folgt bald.“, „Das Inventar folgt bald.“ (`ui_strings.csv`). Sichtdauer **2,8 s ± 0,5 s** (`GameHud.cs:2856`); Toast verdeckt keinen Pflichtinhalt; bei zweimal Tippen keine zwei Toasts übereinander |
| FW-19 | N1 bis N6 Gegenprobe | – | Im Release-APK sind 0 der sechs nicht erreichbaren Fenster auffindbar: kein Rechtliches-/Einstellungs-Eintrag auf dem Startbild, kein Ruka-Splash beim Tippen auf eine Heldenkarte, kein alter Quest-Dialog, kein Status-Chip, kein Debug-Overlay. Jeder Fund ist ein Befund |
| FW-20 | F19 Beenden-Dialog | A, B, D, E, F; C über AZ-05, AZ-21 bis AZ-23 | **Soll-Fenster 19** (Entscheidung New Bot, 08.12.2026 06:59 MEZ). Öffnet per Android-Zurück im Dorf (AZ-05). Titel, Text und die Knöpfe „Abbrechen“/„Beenden“ vollständig lesbar (Beschriftungen aus dem Build ablesen); Stil D2 (Punkt F); Schrift nach Abschnitt 7. Schließen per „Abbrechen“ und per erneutem Zurück wie AZ-21; „Beenden“ wie AZ-22. Fehlt der Dialog in der APK, ist das ein Befund (wie AZ-05) |
| FW-21 | F20 Kampfansicht Level 1, **bedingt, nur wenn im Build vorhanden** | A, D, E, F; B und C nur, wenn die Kampfansicht Schließen-Elemente oder eine Zurück-Behandlung hat (aus dem Build ablesen) | **Bedingt** (Entscheidung New Bot, 08.12.2026 06:59 MEZ). Vorab prüfen: Ist in der APK nach „Start“ in der Aufstellungsvorschau eine Kampfansicht sichtbar, bevor das Ergebnisfenster kommt? **Ja:** F20 ist vorhanden; Punkte A, D, E, F prüfen (kein Überlappen, nichts abgeschnitten, Stil D2), Bildrate im Kampf nach SM-04 (30 fps). **Nein:** Ergebnis **„entfällt“** (kein Durchfall); es gilt weiterhin KA-11 (Ergebnisfenster nach „Start“). Bezug: L-04 und NB-17-Fixrunde (Kampfansicht/Level 1). Keine Sollwerte für Inhalt oder Dauer der Kampfansicht im gelesenen Code: **Werte aus dem Build ablesen und notieren** |

## 5. Dock-Tabs (Dock A „Dunkles Glas“)

Code: `HudD2View.cs:721` `SelectDockTab`; Tabs und Schlüssel `HudD2Layout.DockKeys`: `dorf`, `helden`, `karte`, `armee`, `gilde`, `inventar` (`HudD2Navigation.cs`). **Vier** Tabs schalten eine Seite (Dorf, Helden-Liste, Karte, Armee); **Gilde und Inventar** zeigen nur eine Meldung („folgt bald“, F18) und ändern die aktive Markierung nicht (`selectedDockIndex` bleibt). Die Seitenumschaltung blendet mit `ui.screen_fade_sec` = **0,18 s** über (`GameHud.cs:711`, `game_config.csv`). Das belegt, dass 300 ms nur mit rund 120 ms Reserve für das Seitenbild einzuhalten ist.

**Messverfahren Reaktionszeit:** Entwickleroption „Berührungen anzeigen“ an. Bildschirmaufnahme mit `adb shell screenrecord --size 720x1600 --bit-rate 8000000 --time-limit 60 /sdcard/dock.mp4` (liefert bis 60 Bilder/s; 1 Bild = 16,7 ms), mit `adb pull` holen. Im Video Einzelbilder zählen: **t0** = erstes Bild mit sichtbarem Berührungspunkt auf dem Tab, **t1** = erstes Bild mit aktiver Hervorhebung des neuen Tabs, **t2** = erstes Bild, in dem der Seitenkopf der Zielseite vollständig deckend steht. Reaktionszeit = (Bildnummer − Bildnummer t0) × 16,7 ms. Die Messunsicherheit (± 1 Bild = ± 17 ms und die Berührungsanzeige) steht im Protokoll. Pro Gerät 10 Wechsel, Bildschirm-Aufnahme ohne parallel laufendes Logcat auf G-C.

| ID | Prüfung | Schritte | Bestanden-Kriterium (messbar) |
|---|---|---|---|
| DT-01 | Alle 6 Tabs da | Dorf öffnen, Dock ansehen | Genau 6 Tabs in der Reihenfolge Dorf, Helden, Karte, Armee, Gilde, Inventar; jeder mit Icon und Beschriftung; Beschriftung vollständig sichtbar; Dock liegt vollständig über der Gestenleiste/Navigationsleiste (kein Tab zu < 100 % sichtbar) auf G-A und G-B |
| DT-02 | Jeder Tab schaltet | Tabs Helden → Karte → Armee → Dorf je 1× tippen | Nach je **1 Tipp** zeigt die Seite den Titel der Zielseite (Helden-Liste, Karte, Armee, Dorf) und sonst nichts von der vorherigen Seite; 0 Exceptions im Logcat; Ablauf 3× wiederholt mit gleichem Ergebnis |
| DT-03 | Gilde und Inventar | Tab Gilde, dann Tab Inventar tippen | Meldung „Die Gilde folgt bald.“ bzw. „Das Inventar folgt bald.“ erscheint; Seite darunter und aktive Hervorhebung unverändert; Meldung weg nach 2,8 s ± 0,5 s |
| DT-04 | Aktive Hervorhebung | Nach jedem Wechsel in DT-02 Screenshot | Genau **ein** Tab hat Platte, Indikator, aktives Icon und aktive Beschriftungsfarbe (`dock.label.active`); die anderen 5 haben keine Platte und keinen Indikator. Anzahl aktiver Tabs ≠ 1 ist Befund. Auch nach Zurück aus Bauen, Helden-Detail und Karte-Overlay stimmt die Markierung mit der sichtbaren Seite überein; auf der Bauen-Seite **ablesen und notieren**, welcher Tab aktiv ist |
| DT-05 | Reaktionszeit < 300 ms | Messverfahren oben; 10 Wechsel zwischen den 4 Seiten-Tabs je Gerät G-A, G-B (und G-C) | **t1 < 300 ms und t2 < 300 ms** bei **10 von 10** Wechseln; größter Wert und Mittelwert im Protokoll. Ein einzelner Wert ≥ 300 ms ist Befund (sichtbare Verzögerung); ≥ 1 000 ms Blocker. Sind t1 und t2 nicht trennbar, gilt t2 |
| DT-09 | Erster Wechsel direkt nach dem Start (P4i) | Frischinstallation; sobald das Dorf bedienbar ist (Stoppuhr), innerhalb von 5 s nacheinander Helden, Armee, Karte und den Bauen-Knopf tippen. Hintergrund: Commit `22b1e30` baut die Seiten Bauen, Armee, Helden **verteilt nach** dem Dorf und bei Bedarf (`MenuD2Screens.EnsurePageBuilt`, `GameHud.AllPagesBuilt`) | Jede Seite erscheint **vollständig** (Kopf und Karten), nie als leere oder halb gebaute Seite; t2 < **300 ms** wie DT-05. Dauer ≥ 300 ms oder leere Seite: Befund. Der Wert, ab wann alle Seiten gebaut sind, ist **aus dem Build abzulesen** (kein Sollwert) |
| DT-06 | Kein doppeltes Öffnen | (a) denselben Tab 2× im Abstand < 200 ms tippen; (b) Tab A und sofort Tab B (< 200 ms); (c) 20 Tipps in 5 s quer über alle 6 Tabs | Danach genau **eine** Seite sichtbar, kein Überlappen von Seitenkopf und Inhalt, Dock einmal vorhanden, kein „Geisterbild“ der alten Seite nach 1 s; **ein** Android-Zurück führt von der Seite ins Dorf (nicht zweimal nötig); Logcat ohne `Exception` und ohne „D2-Dock-Tab hat keine Route“ |
| DT-07 | Tab wechseln mit offenem Fenster | Je einmal bei offenem Lager-Fenster, Gebäudepanel, Level-Details, Aufstellungsvorschau, Ergebnisfenster, Quest-Board: einen Seiten-Tab tippen | Nach dem Wechsel bleibt **kein Rest** des vorherigen Fensters stehen (Level-Details, General-Knopf, Ergebnisfenster, Vorschau). Wenn das Dock unter einem Overlay nicht antippbar ist, ist das **kein** Fehler; Verhalten pro Fenster in der Bemerkung notieren |
| DT-08 | Tippfläche | Screenshot je Dock-Tab im Dorf, Tabbreite und -höhe ausmessen | Tippfläche je Tab ≥ **120 × 120 Canvas-px** (`vorlage_D2.md`). Zusatzmessung ≥ **48 dp** (= 144 Canvas-px bei 360 dp Breite, GDD 21.1); die zwei Zielwerte widersprechen sich (L-08), beide Messwerte eintragen |

## 6. Android-Zurück je Fenster und Szene

**Wie der Code arbeitet:** Zurück wird als Escape-Taste gelesen (`HudD2Navigation.BackPressedThisFrame`, Input System per Reflection oder Legacy-Input, `HudD2Navigation.cs:19-29`). Das gilt nur, wenn die Android-Zurück-Geste in diesem Build tatsächlich als Escape ankommt. **AZ-01 prüft das zuerst**. `GameHud.HandleAndroidBack` (`GameHud.cs:656-693`) arbeitet in dieser Reihenfolge ab: alter Quest-Dialog → Epochen-Dialog → Ruka-Splash → Quest-Board (schließt komplett) → Ergebnisfenster → Lager-Fenster → Gebäudepanel → Helden-Detail → Level-Details → Status → sonst, wenn nicht Dorf, **Dorf**. Im gelesenen Stand `22b1e30` passiert im Dorf nichts. **Entscheidung New Bot, 08.12.2026 06:52 MEZ: Fürs Spielbare wird ein Beenden-Dialog im D2-Stil gebaut.** Damit gilt für das Dorf die Erwartung „Zurück öffnet den Dialog“ (AZ-05, AZ-21 bis AZ-23). Der Dialog ist im gelesenen Code noch nicht vorhanden; Fundstellen und Texte sind deshalb aus dem Build abzulesen. Eigene Zurück-Behandlung hat sonst nur der Startbildschirm (`StartScreenView.cs:177-200`, nur Info-/Einstellungspanel, beide unerreichbar).

**Bewertungsregel:** Die Spalte „Erwartung nach Code“ ist die Erwartung. Weicht das Gerät davon ab, ist das ein **Befund**. Ist im Code gar nichts definiert (Zeilen AZ-02 bis AZ-04), prüft der Test, was passiert, hält es fest und meldet es als **Befund „nicht definiert“**; der Test selbst gilt dann als „Beobachtung dokumentiert“. Für das Dorf (AZ-05) ist die Erwartung durch die Entscheidung vom 08.12. 06:52 MEZ festgelegt: Beenden-Dialog.

| ID | Szene/Fenster | Aktion | Erwartung nach Code (Quelle) | Bestanden-Kriterium |
|---|---|---|---|---|
| AZ-01 | Dorf mit offenem Lager-Fenster | Zurück | Lager-Fenster schließt, Dorf bleibt (`HudD2View.cs:68-73`) | Fenster nach 1× Zurück weg, App im Vordergrund. Gelingt das nicht, ist die Zurück-Geste in diesem Build nicht angebunden: **Blocker für alle weiteren AZ-Zeilen** |
| AZ-02 | Ladebild (F01) | Zurück | Nicht definiert; `GameHud.Update` verarbeitet Zurück nur nach dem Aufbau (`GameHud.cs:198-210`) | Verhalten festhalten (nichts / App in Hintergrund / App beendet). Kein Absturz mit Fehlermeldung, kein ANR. **Befund-Eintrag „nicht definiert“** |
| AZ-03 | Startbildschirm (F02) | Zurück | Nicht definiert (nur Info/Einstellungen, beide nicht erreichbar) | Wie AZ-02; zusätzlich: Dorf darf dadurch **nicht** ohne Tippen/Altersabfrage erscheinen |
| AZ-04 | Altersabfrage (F03) | Zurück | Nicht definiert (kein Handler in `AgeGateDialog.cs`) | Wie AZ-02; zusätzlich: Es darf **kein** Dorf ohne Altersauswahl erscheinen und keine Altersgruppe gespeichert werden (nach Neustart muss die Abfrage wieder kommen) |
| AZ-05 | Dorf (F04), kein Fenster offen | Zurück | **Der Beenden-Dialog im D2-Stil öffnet sich** (Entscheidung New Bot, 08.12.2026 06:52 MEZ). Im gelesenen Stand `22b1e30` hat `HandleAndroidBack` keinen Zweig für das Dorf; der Dialog wird gebaut | Nach 1× Zurück ist der Dialog sichtbar, vollständig (Titel, Text, Knöpfe „Abbrechen“ und „Beenden“ bzw. die Beschriftungen aus dem Build, ablesen), 0 Exceptions im Logcat. Das Dorf liegt darunter (ob gedimmt, aus dem Build ablesen), die App bleibt im Vordergrund. Passiert **nichts**, oder verlässt die App ungefragt den Vordergrund, ist das ein **Befund** (Dialog fehlt bzw. falsches Verhalten). **Der frühere Befund „nichts passiert“ ist damit zur Erwartung geworden, die mit dem Dialog bestanden ist** |
| AZ-06 | Gebäudepanel (F06) | Zurück | Panel schließt, Seite darunter bleibt (`MenuD2Screens.cs:254-260`) | 1× Zurück → Panel weg, Kosten unverändert, Dorf sichtbar |
| AZ-07 | Bauen (F07) | Zurück | Dorf (`GameHud.cs:692`) | 1× Zurück → Dorf; Dock zeigt Dorf aktiv |
| AZ-08 | Helden-Liste (F08) | Zurück | Dorf | wie AZ-07 |
| AZ-09 | Helden-Detail (F09) | Zurück | **Helden-Liste**, nicht Dorf (`MenuD2Screens.cs:261-265`) | 1× Zurück → Liste; 2× → Dorf |
| AZ-10 | Armee (F10) | Zurück | Dorf | wie AZ-07 |
| AZ-11 | Karte (F11) ohne Overlay | Zurück | Dorf | wie AZ-07 |
| AZ-12 | Level-Details (F12) | Zurück | Details schließen, Karte bleibt (`MapPageLayout.cs:1027-1032`) | 1× Zurück → Karte ohne Details |
| AZ-13 | Aufstellungsvorschau (F13) | Zurück | **Nicht definiert für die Vorschau**: `MapPageLayout.HandleBack` kennt nur die Level-Details. Der Code fällt auf „Seite ≠ Dorf → Dorf“ zurück (`GameHud.cs:692`); die Vorschau wird beim Seitenwechsel abgeräumt (`MapPageLayout.cs:288-300`). Erwartung des Spielers: zurück zur Karte | Beobachten: landet das Spiel im **Dorf** statt auf der Karte, ist das **Befund** (geht in die **NB-17-Fixrunde**, Entscheidung New Bot, 08.12.2026 06:52 MEZ; der Testfall bleibt unverändert). Kein Kampf darf gestartet worden sein; Armee-Bestand und Ressourcen unverändert; General-Knopf nicht mehr sichtbar |
| AZ-14 | Ergebnisfenster (F14) | Zurück | Fenster schließt, Seite darunter bleibt (Karte) (`GameHud.cs:678-682`) | 1× Zurück → Fenster weg. Kontostand unmittelbar davor und danach identisch (keine doppelte oder fehlende Gutschrift gegenüber KA-12/13) |
| AZ-15 | Quest-Board, Listenansicht (F15) | Zurück | Board schließt (`GameHud.cs:673-677`) | 1× Zurück → Dorf, Board weg |
| AZ-16 | Quest-Detail (F16) | Zurück | **Schließt das gesamte Board**; der Pfeil im Fenster dagegen führt nur zur Liste (`CoreFlowOverlays.cs:640-649`) | 1× Zurück → Dorf. Der Unterschied zum Pfeil ist **Befund (Inkonsistenz)**, wenn er sichtbar wird (Beobachtung: Pfeil → Liste, Zurück → Dorf) |
| AZ-17 | Epochen-Dialog (F17) | Zurück | Dialog schließt wie „Später“ (`GameHud.cs:663-667`) | nur prüfbar, wenn erreichbar; sonst „nicht prüfbar“ |
| AZ-18 | Meldung (F18) | Zurück während Toast | Kein eigener Handler; wirkt wie auf der Seite darunter | Nach Zurück bleibt kein Toast stehen und die Seite verhält sich wie AZ-05/07..11 |
| AZ-19 | Schnell mehrfach | 5× Zurück innerhalb 2 s aus Quest-Detail, später aus Helden-Detail | Schließt Schritt für Schritt bis Dorf, dann öffnet sich der Beenden-Dialog | Endzustand Dorf; bei weiteren Zurück-Drücken öffnet sich der Beenden-Dialog (AZ-05), 0 Exceptions im Logcat, kein Hänger |
| AZ-20 | Zurück nach Hintergrund | Fenster öffnen (z. B. Gebäudepanel), Home, App wieder öffnen, Zurück | wie AZ-06 | Fenster wie vor dem Hintergrund, Zurück schließt es |
| AZ-21 | Beenden-Dialog offen | Knopf „Abbrechen“ tippen; danach erneut: Dialog öffnen und **erneut Zurück** | Der Dialog schließt, das Spiel läuft weiter (Entscheidung New Bot, 08.12.2026 06:52 MEZ) | Beide Wege einzeln prüfen: Nach „Abbrechen“ und nach erneutem Zurück ist der Dialog weg (0 Restelemente), das **Dorf** ist sichtbar und bedienbar (Dock reagiert, Gebäude antippbar), die App läuft weiter (Prozess `adb shell pidof com.epodarien.prototype` unverändert). Ressourcen und Gebäudestufen vor und nach dem Schließen identisch (± Ertrag Δt, Abschnitt 3). Danach 1× Zurück öffnet den Dialog erneut |
| AZ-22 | Beenden-Dialog offen | Zustand notieren (Gebäudestufen, Ressourcen, Armee, aktive Quest, Kampagne). Knopf „Beenden“ tippen | Die App wird beendet; der Speicherstand bleibt beim Kaltstart erhalten (Entscheidung New Bot, 08.12.2026 06:52 MEZ) | Nach „Beenden“ ist die App nicht mehr im Vordergrund (Launcher/Home sichtbar) und `adb shell pidof com.epodarien.prototype` liefert **keine** PID. Kaltstart aus dem Launcher: Stand = notierter Stand (± Offline-Ertrag, Regeln wie KA-15), Altersabfrage erscheint nicht. Der Speichervorgang beim Beenden ist im Code `GameBootstrap.cs:341` `OnApplicationQuit` (ob er beim Beenden über den Dialog greift, ist am Build zu prüfen). Logcat ohne `FATAL EXCEPTION` |
| AZ-23 | Beenden-Dialog offen | Screenshot auf G-A und G-B neben eine D2-Vorlage legen (Abschnitt 4.2 Punkt F, Anhang B) | Dialog im Stil D2 „Obsidian & Glut“, Texte lesbar (Entscheidung New Bot, 08.12.2026 06:52 MEZ) | Punkte D, E, F aus 4.2 erfüllt: kein Überlappen, nichts abgeschnitten, Palette D2, kein Blau, kein `hud_c_`-Sprite. Schrift und Kontrast nach Abschnitt 7: Fließtext ≥ 36 Canvas-px, kompakte Labels ≥ 30 Canvas-px, Kontrast ≥ 4,5 : 1. Knöpfe ≥ 120 × 120 Canvas-px (`vorlage_D2.md`). Texte ohne Platzhalter und ohne fehlende Zeichen (TX-04, TX-05) |

## 7. Texte lesbar

**Maße.** Der Canvas ist immer 1080 breit (`CanvasScaler` 1080×1920, `matchWidthOrHeight = 0`). Auf G-A (720 px, 320 dpi) und G-B (1080 px, 480 dpi) ist die Breite beide Male 360 dp, also **1 sp = 3 Canvas-px**. Umrechnung für Messungen: Canvas-px = Geräte-px × 1080 / Bildschirmbreite in px (G-A: × 1,5; G-B: × 1,0).

**Schwelle Mindestschrift (harte Schwellen, Entscheidung New Bot, 08.12.2026 06:52 MEZ).**

| Textart | Schwelle | In Canvas-px (1 sp = 3 Canvas-px bei 360 dp Breite) |
|---|---|---|
| **Fließtext** | ≥ **12 sp** | ≥ **36 Canvas-px** (bei 1080×1920) |
| **Kompakte Labels** und **Auto-Size-Minimum** | ≥ **10 sp** | ≥ **30 Canvas-px** |

**Alles darunter ist ein Befund, der vor Freitag behoben wird.** Zuordnung (QA-Festlegung, **bestätigt durch New Bot am 08.12.2026 um 06:59 MEZ**): *Fließtext* = zusammenhängende Sätze (Beschreibungen, Hinweise, Dialogtexte, Altersabfrage-Text, Questbeschreibung, Ergebnis-/Verlusttext, Untertitel mit Satz). *Kompakte Labels* = kurze Beschriftungen (Tab-Labels, Chips, Dock-Labels, Kostennamen, Captions, Mengen und Namen in Kacheln, Kategorie-Labels). Ist die Zuordnung eines Textes unklar, gilt die strengere Schwelle (36 px) und die Unklarheit steht in der Bemerkung (ebenfalls bestätigt durch New Bot am 08.12.2026 um 06:59 MEZ).

**Warum die Untergrenze im Code zählt:** Ein Text mit fester Größe kann durch Auto-Size bis zu seinem Minimum schrumpfen. Das Theme `ui_d2_theme.json` setzt bei den meisten Stilen `min_size` 20 und schaltet Auto-Size ein, wenn `min_size < size` (`UiTypography.cs:150-153`); zusätzlich können der Laufzeit-Schutz `TmpVisibilityGuard` (`MinimumFontSize = 8`, `TmpVisibilityGuard.cs:15`, bei verschluckten Texten) und `MenuD2Text.Apply` → `FitLineVertically` (Untergrenze 8, `MenuD2Components.cs:37`) ein Minimum von 8 px setzen. Deshalb wird **jeder Text im ungünstigsten Zustand** gemessen (längster Text, größte Zahl, alle Tabs und Chips) und zusätzlich jedes **eingestellte Auto-Size-Minimum** mit der Schwelle 30 px verglichen (TX-10).

### 7.1 Zu prüfende Stellen aus dem Code (Stand `22b1e30`, Canvas-px)

Werte sind die im Code gesetzten Größen, keine Messung am Build. **Achtung:** `MenuD2Screens.MakeText` übernimmt bei vorhandenem Theme die Stilwerte `body`/`panel_title` (Größe 24/40, min 20; `MenuThemeD2.cs:173-176`), die übergebene Größe greift nur ohne Theme. Welche Größe am Bildschirm erscheint, zeigt nur die Messung. Die Liste nennt die Stellen mit Größen oder Minima unter 30 px, die ich gefunden habe; sie ist keine Garantie auf Vollständigkeit. Maßgeblich ist die Messung am Bildschirm (TX-01, TX-10). „fest“ = feste Größe, „min“ = Auto-Size-Minimum. Bei min unter 30 px ist das Minimum selbst unter der Schwelle; ob der Text am Bildschirm wirklich so klein wird, zeigt erst die Messung.

| Stelle (Datei:Zeile) | Element | Wert | Textart (QA-Zuordnung) | Unter der Schwelle? |
|---|---|---|---|---|
| `TmpVisibilityGuard.cs:15` | Laufzeit-Schutz, setzt `fontSizeMin` | 8 (min) | Auto-Size-Minimum | **ja** (30) |
| `MenuD2Components.cs:37` | `FitLineVertically` über `MenuD2Text.Apply` | ≥ 8 (min) | Auto-Size-Minimum | **ja** (30) |
| `CoreFlowOverlays.cs:1314,1316` | Belohnungsbetrag `RewardAmount_i` in der Quest-Zeile (Board) | 12 fest, 10 min | kompaktes Label | **ja** (30) |
| `MenuD2Screens.cs:836` | Ressourcenname in Kostenzelle der Bauen-Karte | 12 fest | kompaktes Label | **ja** (30) |
| `CoreFlowOverlays.cs:844,847` | Quest-Kategorie `QuestCategory` | 14 fest, 11 min | kompaktes Label | **ja** (30) |
| `MenuD2Screens.cs:568` | Beschriftung „nächste Stufe“ im Gebäudepanel | 14 fest | kompaktes Label | **ja** (30) |
| `MenuD2Screens.cs:616` | Kostenname in der Kostenkachel des Gebäudepanels | 14 fest | kompaktes Label | **ja** (30) |
| `CoreFlowOverlays.cs:549-551` | Tab-Labels im Quest-Board | 14 min | kompaktes Label | **ja** (30) |
| `CoreFlowOverlays.cs:864` | Questbeschreibung `QuestDescription` | 18 fest, 14 min | Fließtext | **ja** (36) |
| `CoreFlowOverlays.cs:1550` | Untertitel `SummarySubtitle` der Zusammenfassungskarte im Quest-Board | 17 fest, 12 min | Fließtext | **ja** (36) |
| `MenuD2Screens.cs:620` | „Vorhanden“-Wert in Kostenkachel | 13 fest | kompaktes Label | **ja** (30) |
| `MenuD2Screens.cs:859` | Status im Bauen | 16 fest, 13 min | kompaktes Label | **ja** (30) |
| `CoreFlowOverlays.cs:1429` | Belohnungsname in Kachel | 15 fest | kompaktes Label | **ja** (30) |
| `MenuD2Screens.cs:559` | Beschriftung „aktuelle Stufe“ | 16 fest | kompaktes Label | **ja** (30) |
| `CoreFlowOverlays.cs:256` | Belohnungsname `Name` | 18 fest | kompaktes Label | **ja** (30) |
| `HudD2View.cs:481` | Quest-Hinweis im Dorf | 18 fest | Fließtext | **ja** (36) |
| `CoreFlowOverlays.cs:69` | Zeile „Wiederholung · 30% Beute“ | 19 fest | kompaktes Label | **ja** (30) |
| `MenuD2Screens.cs:473` | Untertitel im Bauen-/Helden-Kopf | 20 fest | Fließtext | **ja** (36) |
| `ui_d2_theme.json` (`typography[*].min_size`) | die meisten Stile: min 20; `button_primary` 30; `topbar_value` 28 | 20 bis 30 (min) | Auto-Size-Minimum | **ja**, wo unter 30 |
| `MenuD2Screens.cs:1703` | Filter-Chips (`MakeCompactFilterButton`) | 22 fest, 14 min | kompaktes Label | **ja** (30) |
| `MenuD2Screens.cs:1731` | Filter-Beschriftungen (`CompactFilterLabels`) | ≥ 13 (min) | kompaktes Label | **ja** (30) |
| `MenuD2Screens.cs:1375,1395` | Texte auf Heldenkarten (`MakeHeroCardText`) | 15 min | kompaktes Label | **ja** (30) |
| `HeroDetailScreen.cs:579` | Fähigkeitsbeschreibung im Helden-Detail | 20 fest, 16 min | Fließtext | **ja** (36) |
| `StartScreenView.cs:255` | Knopfbeschriftung auf dem Startbild | 26 fest, 18 min | kompaktes Label | **ja** (30) |
| `HudD2Layout.cs:98` | Dock-Label inaktiv | 30 fest | kompaktes Label | nein (genau 30) |
| `HudD2Layout.cs:97` | Dock-Label aktiv | 34 fest | kompaktes Label | nein |

**Messmethode Schriftgröße (Kalibrierung ohne Unity):** Screenshot mit `adb exec-out screencap -p > shot.png`. Im selben Screenshot die Höhe eines Großbuchstabens (ohne Unterlänge) des zu messenden Textes in Pixeln bestimmen (Bildbearbeitung oder Python/Pillow, Anhang C) und mit der Großbuchstabenhöhe der Dock-Beschriftung (inaktiv **30 Canvas-px** laut `HudD2Layout.cs:98` `DockInactiveLabelFont`; aktiv 34, `:97`) vergleichen: Schrift = 30 × (Höhe Messtext / Höhe Dock-Label inaktiv), gleiche Schriftfamilie vorausgesetzt. Bei anderer Familie nur Näherung; das steht in der Bemerkung. Hinweis: Die 30 stammt aus dem Quellcode (Layout-Konstante), nicht aus einer Messung am Build.

| ID | Prüfung | Schritte | Bestanden-Kriterium (messbar) |
|---|---|---|---|
| TX-01 | Mindestschrift Fließtext (≥ 12 sp = 36 Canvas-px) | Je Fenster F01 bis F19 (F19 = Beenden-Dialog, dazu AZ-23) und bedingt F20 (FW-21) ein Screenshot auf G-A und G-B, im ungünstigsten Zustand (längste Texte); jeden **Fließtext** messen (Messmethode unten); zusätzlich die Stellen aus 7.1 mit Textart „Fließtext“ gezielt aufsuchen | Jeder Fließtext ≥ **36 Canvas-px (12 sp)**, gemessen im ungünstigsten Zustand. Kleinste Stelle je Fenster eintragen. Jede Stelle darunter: ein Befund mit Fenster, Messwert und Ausschnitt; er wird **vor Freitag** behoben. Gezielte Stellen laut Code: Questbeschreibung (`CoreFlowOverlays.cs:864`, min 14), `SummarySubtitle` (`:1550`, min 12), Quest-Hinweis im Dorf (`HudD2View.cs:481`, 18), Untertitel im Bauen-/Helden-Kopf (`MenuD2Screens.cs:473`, 20) |
| TX-10 | Mindestschrift kompakte Labels und Auto-Size-Minimum (≥ 10 sp = 30 Canvas-px) | Dieselben Screenshots wie TX-01; jeden **kompakten Label**-Text messen; zusätzlich jedes eingestellte **Auto-Size-Minimum** aus 7.1 prüfen (Code-Wert) und am Bildschirm nachsehen, ob ein Text wirklich so klein wird | Jedes kompakte Label ≥ **30 Canvas-px (10 sp)**, gemessen im ungünstigsten Zustand. Jedes Auto-Size-Minimum im Code ≥ **30 Canvas-px**; ein Minimum darunter ist ein Befund, auch wenn der Text am Bildschirm größer ist (er kann bei Platznot schrumpfen), mit Fundstelle. Jede Stelle darunter: Befund mit Messwert und Ausschnitt; er wird **vor Freitag** behoben. Gezielte Stellen laut Code: Laufzeit-Schutz `TmpVisibilityGuard.cs:15` (8), `MenuD2Components.cs:37` (8), Belohnungsbetrag `CoreFlowOverlays.cs:1316` (min 10), Kostenzellen `MenuD2Screens.cs:836,946,957` (12 bzw. min 10), Quest-Kategorie `CoreFlowOverlays.cs:847` (min 11), Quest-Board-Tabs `CoreFlowOverlays.cs:549-551` (min 14), Theme `min_size` 20 |
| TX-02 | Kontrast | Je Fenster ein Screenshot (nicht JPEG-komprimiert); Vorder- und Hintergrundfarbe jedes Texttyps als Pixelwert nehmen (Anhang C); Verhältnis nach WCAG 2.2 | Normaler Text ≥ **4,5 : 1**; nur für „große Schrift“ nach WCAG 1.4.3 (≥ 24 sp = 72 Canvas-px, fett ≥ 18,7 sp = 56 Canvas-px) und für Komponenten gilt ≥ 3 : 1; gesperrte/inaktive Elemente nach WCAG ausgenommen, aber lesbar sein sollen sie trotzdem (Wert eintragen). Verdachtsstellen: Chip-Text R/SR/SSR (`ENDE_P4H.md`), Muted-Text #B9A988 auf Panel, Text auf Key-Art im Startbild. Auf dem Verlauf der Panels den **ungünstigsten** Hintergrundpunkt im Textbereich nehmen |
| TX-03 | Nichts abgeschnitten | Alle Fenster, G-A und G-B, Normalzustand und größter Zahlenzustand (große Ressourcenwerte, lange Heldennamen, lange Questtitel) | 0 Texte mit Endung „…“ oder halb sichtbaren Buchstaben bei Pflichttext (Titel, Knöpfe, Kosten, Werte); 0 Texte, die über den Rand ihrer Karte, des Knopfes oder des Displays ragen. Großzahlen: Werte ≥ 1 000 sind lesbar gekürzt (z. B. `1,2K`) und nicht abgeschnitten |
| TX-04 | Keine Platzhalter | Jedes Fenster ansehen; zusätzlich Logcat auf `[UiStrings]` | 0 sichtbare Texte, die wie ein Schlüssel aussehen (Punkte und Kleinbuchstaben wie `hud.d2.quest.title.q01`, `battle.result.…`, `army.…`), 0 sichtbare `{0}`, `{1}`, `%s`, „null“, „TODO“, „Lorem“, „XXX“; `adb logcat -d -s Unity \| findstr UiStrings` zeigt 0 Zeilen mit „Key … nicht auflösbar“ oder „fehlt“ (Fehlender Schlüssel gibt den Schlüssel selbst aus, `UiStrings.cs:506-528`) |
| TX-05 | Fehlende Zeichen | Alle Fenster; Heldennamen, Questtexte, Beschreibungen | 0 Kästchen („□“), 0 Fragezeichen anstelle von Zeichen, 0 Leerstellen, wo ein Buchstabe fehlt. Schriften im Projekt: Baloo 2, Nunito, Noto Sans JP (`Assets/_Project/Fonts`) |
| TX-06 | Umlaute und Sonderzeichen | Gezielt lesen: „Häuptlingsfeuer“, „Holzfällerlager“, „Muschelstrand“ (kein Umlaut, Vergleich), „Vorratshöhle“, „Wiederholung · 30% Beute“, „Stärke deine Truppen“, „Keulenträger“, „Speerjäger“, „Überlebt“, „Größe“, `ß`, `·`, „…“ | Jeder Eintrag exakt wie in `ui_strings.csv` bzw. `buildings.csv`/`units.csv`; 0 Ersatzzeichen, 0 Zeichenketten wie „Ã¤“ oder „ae/oe/ue“ für Umlaute |
| TX-07 | Zahlenformat | Ressourcen mit Wert ≥ 1 000 in Dorf-HUD, Lager-Fenster, Kosten-Kacheln | Dieselbe Zahl hat in allen Fenstern dieselbe Schreibweise; Kosten rot nur bei Fehlbetrag (Vergleich mit Lager) |
| TX-08 | Sprache | Gerätesprache Deutsch, dann Englisch | Deutsch: 0 englische Resttexte. Englisch: nur prüfen, ob die App stabil bleibt; die Sprachumschaltung ist **nicht** Teil der Abnahme (keine Einstellung erreichbar, L-09) |
| TX-09 | Systemschrift groß | Android „Schriftgröße“ auf größte Stufe, App neu starten, Dorf, Bauen, Quest-Board, Ergebnis | GDD 21.1: In-Game-Stufe ersetzt die Systemschrift. Im Code ist **keine** Schriftstufen-Einstellung gefunden (Einstellungen deaktiviert). Erwartung: Layout **unverändert** gegenüber Normalstufe. Abweichung (Schrift wächst, Texte brechen) ist Befund; sonst „besteht“ |

## 8. Smoke und Stabilität

**Logcat mitschneiden (Windows-Eingabeaufforderung/PowerShell):**

```
adb logcat -c
adb logcat -v threadtime -s Unity:V AndroidRuntime:E ActivityManager:W DEBUG:F libc:F > logcat_<Gerät>_<Datum>.txt
```

Auswertung nach dem Lauf: `findstr /i "Exception FATAL ANR Error NullReference" logcat_*.txt` und `findstr /c:"[Bootstrap] Bereit" logcat_*.txt`. Für ANR zusätzlich `adb shell dumpsys activity processes | findstr /i "notResponding"` und `adb logcat -d -b events | findstr am_anr`. Speicher: `adb shell dumpsys meminfo com.epodarien.prototype` (Zeile „TOTAL PSS“; Messzeitpunkt notieren). Bildrate: `adb shell dumpsys gfxinfo com.epodarien.prototype reset`, 60 s nutzen, dann `adb shell dumpsys gfxinfo com.epodarien.prototype` (Zeile „Janky frames“, „50th/90th percentile“). Gesamtlauf ist der Kernablauf KA-01 bis KA-16.

| ID | Prüfung | Schritte | Bestanden-Kriterium (messbar) |
|---|---|---|---|
| SM-01 | Kein Absturz im Kernablauf | KA-01 bis KA-16 mit Logcat auf G-A, G-B | 0 Zeilen `FATAL EXCEPTION`, 0 Prozessneustarts (gleiche PID in `adb shell pidof com.epodarien.prototype` vor/nach Ablauf, ausgenommen bewusste Neustarts in KA-15/16) |
| SM-02 | Kein ANR | Gleicher Lauf, zusätzlich 5× je Dock-Tab hektisch wechseln | 0 Treffer `am_anr` und `ANR in`; kein System-Dialog „reagiert nicht“; die Oberfläche reagiert auf jeden Tipp innerhalb 1 s |
| SM-03 | Logcat ohne Exceptions | Auswertung wie oben | 0 Zeilen mit `Exception` im Prozess der App im Kernablauf. Warnungen (`[Config]`, `[UiStrings]`) einzeln auflisten: jede `[UiStrings]`-Zeile ist ein Befund (siehe TX-04). `Debug.LogError`-Zeilen (`[Bootstrap] …`) sind Blocker |
| SM-04 | Bildrate-Untergrenze | Auf G-C: Dorf 60 s ruhig, Dorf mit Ressourcenbewegung 60 s, Karte 60 s, Quest-Board 30 s durchscrollen; `gfxinfo` je Szene | Untergrenze **30 fps** (`zielgeraet.md`, dort „im Kampf“). Gemessen als: **90.-Perzentil Frame-Zeit ≤ 33,3 ms** je Szene. Der Kampf selbst ist nicht messbar (V-06); Übertrag auf Dorf/Karte ist QA-Annahme. Auf G-A/G-B (Emulator): Wert nur zur Information protokollieren, kein Bestanden/Durchgefallen |
| SM-05 | Hintergrund und Vordergrund | Aus Dorf, aus Quest-Board und aus Gebäudepanel: Home, 30 s warten, App zurück | Rückkehr zur selben Ansicht oder ins Dorf, ohne Absturz; Ressourcen steigen weiter (Offline-Ertrag ≤ 12 h Deckel); kein schwarzes Bild > 3 s; kein doppeltes Fenster |
| SM-06 | Lange Hintergrundzeit | Home, 10 Minuten, App zurück | Spielstand erhalten, kein Crash; Erwartung bei Prozess-Kill durch das System: Neustart mit gespeichertem Stand (KA-15) |
| SM-07 | Drehung und Größenänderung | Gerät drehen (falls Auto-Rotation an) und Split-Screen öffnen | Standardausrichtung Portrait (`BuildScript.cs:80`); die Ansicht bleibt Portrait, kein Absturz. Wird gedreht oder gestreckt, ist das Befund |
| SM-08 | Speicher | G-C: `dumpsys meminfo` nach KA-12 und nach 10 Minuten Dauerbetrieb | App-Speicher (TOTAL PSS) < **1 GB** (`zielgeraet.md`) |
| SM-09 | Akku/Wärme (nur Beobachtung) | 10 Minuten Dorf mit Bildschirm an | Messwerte notieren (`adb shell dumpsys battery`); **kein** Soll im GDD gefunden, deshalb nur Beobachtung (L-10) |
| SM-10 | Installation Update | APK über vorhandene Installation (`adb install -r`) | Installation ohne Fehler; Spielstand nach Update erhalten (nur wenn eine zweite APK-Version vorliegt; sonst „nicht prüfbar“) |
| SM-11 | Netzlos | Flugmodus, Kernablauf KA-01 bis KA-08 | Kernablauf läuft ohne Netz; 0 Fehlermeldungen. Erwartung ist eine **QA-Annahme** (im GDD-Kernablauf steht keine Netzpflicht); der Code enthält Cloud-Sicherungs-Meldungen (`GameBootstrap.cs:477,495`). Abweichung: Rückfrage an Lead Dev statt Urteil |

## 9. Abbruchkriterien und Bewertung

**Rollen.** QA liefert Messwerte, Belege und Einstufung. **Eine Freigabe („GO“) gibt QA nicht;** die Abnahme am 11.12. entscheidet Fabian.

**Stufen.**

| Stufe | Definition | Folge |
|---|---|---|
| **Blocker** | Der Kernablauf oder die App ist nicht benutzbar oder Spielstand geht verloren. Genau diese Fälle: (B1) APK lässt sich nicht installieren oder startet nicht; (B2) Absturz oder ANR im Kernablauf (SM-01/02); (B3) Laden hängt oder dauert **> 30 s** (KA-01 bis KA-03); (B4) Kernablauf kommt vor KA-14 nicht weiter (Sackgasse, Fenster öffnet nicht, Quest nicht abholbar, Kampf liefert kein Ergebnis); (B5) Kosten oder Belohnungen weichen von den Daten ab, so dass der Ablauf nicht mehr stimmt (Abweichung über der Δt-Toleranz aus Abschnitt 3); (B6) Spielstand nach Neustart verloren oder zurückgesetzt (KA-15/16); (B7) `Debug.LogError`-Zeile `[Bootstrap] …` oder `GameDatabase fehlt` im Logcat; (B8) Android-Zurück kommt nicht an (AZ-01) | **Abbruchregel:** Bei einem Blocker im Kernablauf (KA) wird der Lauf auf diesem Gerät **abgebrochen**, der Blocker mit Beleg gemeldet, danach wird nach der Korrektur **ab KA-01 mit frischer Installation** neu gestartet. Blocker außerhalb des Kernablaufs (Dock, Zurück, Text) stoppen nur den jeweiligen Bereich; übrige Bereiche laufen weiter |
| **Befund** | Alles, was der Spieler **sieht** und was dem Kriterium oder dem Stil D2 widerspricht: Überlappung, Abschneiden, falscher oder fehlender Text, falsche Farbe oder Form, Schrift unter der Schwelle, Kontrast < 4,5 : 1, Reaktion ≥ 300 ms, Fenster bleibt hängen, falsche Zurück-Ziele, Platzhalter. **Fabians Regel: „Wenn man es nicht sieht ist es mir egal … Optik ist alles.“** Sichtbar ⇒ Befund, unabhängig von der Größe | Wird als GitHub-Issue gemeldet (Abschnitt 10) und im Protokoll mit Beleg geführt |
| **Ausnahmeliste** | Abweichung, die man im Spiel **nicht sieht** (z. B. 1 px Versatz unter dem Wahrnehmbaren, Logcat-Warnung ohne sichtbare Wirkung) | Kein Issue. Eintrag in die Ausnahmeliste mit **Messwert und Nahaufnahme**, Fabian entscheidet |
| **Beobachtung** | Verhalten, für das es **keinen Sollwert** gibt (z. B. Lagerkappe vor der NB-17-Fixrunde, Akku). Zurück im Dorf hat seit 08.12. 06:52 MEZ einen Sollwert (Beenden-Dialog, AZ-05). Messwert und Verhalten werden festgehalten, aber nicht bewertet | Steht im Protokoll; die Soll-Entscheidung steht in Abschnitt 12 |

**Ergebniswerte im Protokoll:** `OK`, `Befund`, `Blocker`, `Beob.` (Beobachtung), `n.p.` (nicht prüfbar, Grund in der Bemerkung), `entfällt` (nur für bedingte Testfälle, deren Bedingung nicht eintritt, z. B. FW-21 ohne Kampfansicht; zählt nicht als Durchfall). Ein Testfall ist `OK` nur, wenn **alle** Teilkriterien erfüllt sind. `n.p.` ist nie `OK`; die Menge der `n.p.` steht im Abnahmebericht.

## 10. Meldung von Fehlern (GitHub-Issue-Vorlage)

Meldung als Issue in `Xenatosa/epodarien`, **nur auf Anweisung** (Fabian oder New Bot) und nur als `Xenatosa`. Ein Befund = ein Issue; Blocker zuerst. Labels nur setzen, wenn sie im Repo existieren (nicht angelegt, nicht erfunden).

```
Titel: [Abnahme APK 11.12.] <Testfall-ID> <Fenster/Bereich>: <Befund in einem Satz>

**Stufe:** Blocker | Befund
**Testfall:** <ID, z. B. FW-14 oder KA-12>
**Stand:** Branch <…>, Commit <…>, Version auf dem Startbild <…>, APK-Quelle (Artefaktname/Run oder lokaler Build)
**Gerät:** G-A | G-B | G-C, Android-Version, Auflösung/dpi
**Schritte:**
1. …
2. …
**Erwartet (mit Quelle):** <Wert/Text laut Datei oder GDD-Kapitel>
**Tatsächlich (gemessen):** <Wert mit Einheit>
**Beleg:** <Screenshot-/Videopfad>, Logcat-Ausschnitt (ohne Geheimnisse)
**Sichtbar für den Spieler:** ja | nein  (nein ⇒ Ausnahmeliste statt Issue)
**Wiederholbar:** <x von y Versuchen>
```

## 11. Protokolltabelle

Ablage der Belege: `abnahme_2026-12-11/<Gerät>/<ID>_<laufende Nr>.png|mp4|txt`. Pro Testfall und Gerät eine Zeile kopieren, wenn mehrere Geräte geprüft werden. **Ergebnis:** `OK`, `Befund`, `Blocker`, `Beob.`, `n.p.`, `entfällt` (nur bedingte Testfälle, Abschnitt 9).

| ID | Bereich | Gerät (Vorschlag) | Ergebnis | Beleg (Pfad) | Bemerkung |
|---|---|---|---|---|---|
| UM-01 | Testumgebung | G-A/G-B/G-C | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| UM-02 | Testumgebung | G-A/G-B/G-C | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| UM-03 | Testumgebung | G-A/G-B/G-C | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| UM-04 | Testumgebung | G-A/G-B/G-C | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| UM-05 | Testumgebung | G-A/G-B/G-C | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| KA-01 | Kernablauf | je Gerät | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| KA-02 | Kernablauf | je Gerät | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| KA-03 | Kernablauf | je Gerät | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| KA-04 | Kernablauf | je Gerät | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| KA-05 | Kernablauf | je Gerät | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| KA-06 | Kernablauf | je Gerät | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| KA-07 | Kernablauf | je Gerät | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| KA-08 | Kernablauf | je Gerät | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| KA-09 | Kernablauf | je Gerät | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| KA-10 | Kernablauf | je Gerät | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| KA-11 | Kernablauf | je Gerät | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| KA-12 | Kernablauf | je Gerät | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| KA-13 | Kernablauf | je Gerät | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| KA-14 | Kernablauf | je Gerät | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| KA-15 | Kernablauf | je Gerät | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| KA-16 | Kernablauf | je Gerät | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| FW-01 | Fenster | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| FW-02 | Fenster | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| FW-03 | Fenster | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| FW-04 | Fenster | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| FW-05 | Fenster | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| FW-06 | Fenster | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| FW-07 | Fenster | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| FW-08 | Fenster | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| FW-09 | Fenster | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| FW-10 | Fenster | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| FW-11 | Fenster | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| FW-12 | Fenster | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| FW-13 | Fenster | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| FW-14 | Fenster | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| FW-15 | Fenster | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| FW-16 | Fenster | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| FW-17 | Fenster | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| FW-18 | Fenster | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| FW-19 | Fenster | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| FW-20 | Fenster | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| FW-21 | Fenster (bedingt) | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. ☐ entfällt | | |
| DT-01 | Dock-Tabs | G-A, G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| DT-02 | Dock-Tabs | G-A, G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| DT-03 | Dock-Tabs | G-A, G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| DT-04 | Dock-Tabs | G-A, G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| DT-05 | Dock-Tabs | G-A, G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| DT-06 | Dock-Tabs | G-A, G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| DT-07 | Dock-Tabs | G-A, G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| DT-08 | Dock-Tabs | G-A, G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| DT-09 | Dock-Tabs | G-A, G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-01 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-02 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-03 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-04 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-05 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-06 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-07 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-08 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-09 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-10 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-11 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-12 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-13 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-14 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-15 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-16 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-17 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-18 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-19 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-20 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-21 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-22 | Android-Zurück | G-A | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| AZ-23 | Android-Zurück | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| TX-01 | Texte lesbar | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| TX-02 | Texte lesbar | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| TX-03 | Texte lesbar | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| TX-04 | Texte lesbar | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| TX-05 | Texte lesbar | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| TX-06 | Texte lesbar | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| TX-07 | Texte lesbar | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| TX-08 | Texte lesbar | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| TX-09 | Texte lesbar | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| TX-10 | Texte lesbar | G-A und G-B | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| SM-01 | Smoke und Stabilität | G-A, G-B, G-C | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| SM-02 | Smoke und Stabilität | G-A, G-B, G-C | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| SM-03 | Smoke und Stabilität | G-A, G-B, G-C | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| SM-04 | Smoke und Stabilität | G-A, G-B, G-C | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| SM-05 | Smoke und Stabilität | G-A, G-B, G-C | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| SM-06 | Smoke und Stabilität | G-A, G-B, G-C | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| SM-07 | Smoke und Stabilität | G-A, G-B, G-C | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| SM-08 | Smoke und Stabilität | G-A, G-B, G-C | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| SM-09 | Smoke und Stabilität | G-A, G-B, G-C | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| SM-10 | Smoke und Stabilität | G-A, G-B, G-C | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |
| SM-11 | Smoke und Stabilität | G-A, G-B, G-C | ☐ OK ☐ Befund ☐ Blocker ☐ Beob. ☐ n.p. | | |

**Messwerte (zusätzlich zur Tabelle):**

| Messung | Gerät | Wert | Einheit | Quelle/Beleg |
|---|---|---|---|---|
| Start bis Startbild (KA-01) | | | s | |
| Start bis Dorf (KA-03/05) | | | s | |
| Kaltstart bis Dorf auf G-C (KA-05) | | | s | |
| Dock-Reaktion t1 / t2, größter von 10 (DT-05) | | | ms | |
| Dock-Reaktion erster Wechsel nach Start (DT-09) | | | ms | |
| Kleinster Fließtext je Fenster (TX-01) | | | Canvas-px | |
| Kleinstes kompaktes Label je Fenster (TX-10) | | | Canvas-px | |
| Niedrigster Kontrast (TX-02) | | | :1 | |
| 90.-Perzentil Frame-Zeit je Szene (SM-04) | | | ms | |
| TOTAL PSS (SM-08) | | | MB | |
| Version auf dem Startbild (`Application.version`) | | | – | |

## 12. Offene Punkte und Lücken

| Nr | Lücke oder offener Punkt | Wirkung auf die Abnahme | Wer entscheidet / was fehlt |
|---|---|---|---|
| L-01 | ~~Für `ui/d2-basis-spielbar` entsteht keine APK in CI.~~ **Geschlossen** (Entscheidung New Bot, 08.12.2026 06:52 MEZ): Die APK wird lokal auf Araor mit `ci/build-apk-local.ps1` gebaut (wie bei c38 und c42), durch die NB-17-Kette von New Bot, sobald Araor online ist, spätestens Do 10.12.2026 abends. Kein Push auf `ci/self-hosted-all` | Offen bleibt nur die Lieferung der APK und ihres Belegs (2.4 Punkt 8) | NB-17-Kette von New Bot |
| L-02 | Kein belegter grüner Unity-Lauf auf dem Teststand (V-02); `22b1e30` lief noch nicht | Risiko Kompilier-/Testfehler vor Abnahme | CI-Lauf auf `22b1e30` abwarten und im Protokoll eintragen |
| L-03 | ~~Mindestschrift-Schwelle offen.~~ **Geschlossen** (Entscheidung New Bot, 08.12.2026 06:52 MEZ): Fließtext ≥ 12 sp (36 Canvas-px), kompakte Labels und Auto-Size-Minimum ≥ 10 sp (30 Canvas-px). Alles darunter ist ein Befund, der vor Freitag behoben wird (7.1, TX-01, TX-10) | Erwartete Befunde an den Stellen in 7.1 | New Bot/Design: Behebung vor Fr 11.12. |
| L-04 | Keine Kampfansicht (V-06): Level-1-Kampf nur als Ergebnisfenster; „FPS im Kampf“ nicht messbar | KA-11 prüft nur Ergebnis; SM-04 misst Dorf/Karte/Quest-Board | **NB-17-Fixrunde** (Entscheidung New Bot, 08.12.2026 06:52 MEZ): Kampfansicht/Level 1. Testfall KA-11 bleibt unverändert. **Bedingter Fenstertestfall FW-21** (Entscheidung New Bot, 08.12.2026 06:59 MEZ): Kommt die Kampfansicht rechtzeitig in den Build, ist sie das 20. Fenster (F20); fehlt sie, gilt FW-21 als „entfällt“, nicht als Durchfall |
| L-05 | Held aufwerten steht in `PLAN_SPIELBAR.md`, ist aber nach Level 1 nicht möglich (20 XP, Stufe 2 kostet 80 XP + 60 Gold, `hero_levels.csv`) | Nicht Teil des Kernablaufs; nur Fenster FW-09 | Fabian/New Bot: Soll-Ablauf klären |
| L-06 | Niederlage-Fenster lässt sich im Release nicht gezielt erzeugen | FW-14 Niederlage evtl. `n.p.` | Lead Dev: Testweg (Debug-Build/Level mit zu hoher Macht) |
| L-07 | Epochenübergang (F17) erst nach Epoche 1 erreichbar | FW-17 `n.p.`, falls Epoche 1 nicht durchspielbar | Entfällt, wenn Auftrag „nur Level 1“ gilt |
| L-08 | Tippfläche: D2-Vorlage ≥ 120 px, GDD ≥ 48 dp (144 Canvas-px) | DT-08 hat zwei Zielwerte | Design: einen Wert wählen |
| L-09 | Einstellungen, Sprachumschalter und Schriftstufe (GDD 21.1) sind im Build nicht erreichbar | TX-08/09 nur Stabilitätsprüfung | Entscheidung: gehört nicht zur APK am 11.12.? |
| L-10 | Für Akku/Wärme gibt es keinen Sollwert | SM-09 nur Beobachtung | Lead Dev: Sollwert oder streichen |
| L-11 | `smoke_checklist.md` (Stand GDD v1.6.13) nennt Siedlerfeuer- und Saison-Countdown; im D2-Dorf-HUD ist beides nicht gebaut (`BuildBar` mit „Siedlerfeuer“-Text, `GameHud.cs:808`, nur Legacy) | Die alte Checkliste und der D2-Build widersprechen sich; im Plan nicht geprüft | Lead Dev: Soll für D2 (Countdown im Dorf?) |
| L-12 | Keine Vorlagenbilder für F01, F05, F10, F12, F13, F17, F18 und den Zustand „Wiederholung“; die 13 Bilder liegen nur auf der Box (`/workspace/codex_jobs/spielbar/p2/out/`), nicht im Repo (Anhang B) | Punkt F (Stil D2) dort nur gegen Palette und Regeln prüfbar | Design: Vorlagen ergänzen oder Prüfregel akzeptieren |
| L-13 | Gerät C (physisches 3-GB-Gerät) nicht benannt/verfügbar | KA-05 (15 s) und SM-04/08 nur dort messbar | Fabian: Gerät benennen |
| L-14 | Der Branch ändert sich weiter (`22b1e30` kam am 08.12. 06:44 MEZ). Fundstellen sind auf `22b1e30` geprüft | Zeilennummern und evtl. Verhalten können bis 11.12. abweichen | Vor dem Test `git diff 22b1e30..<neuer Stand>` prüfen; betroffene Testfälle neu lesen |
| L-15 | Das Startbild nutzt Sprites mit Präfix `hud_c_` (FW-02, `StartScreenView.cs:145,156,232,294,309`) und `InfoInk`; `GUELTIG.md` streicht das HUD v5 (`hud_c_`) | Optik des Startbilds nicht D2-konform möglich | **NB-17-Fixrunde** (Entscheidung New Bot, 08.12.2026 06:52 MEZ): `hud_c_`-Sprites im Startbild. Testfall FW-02 bleibt unverändert |
| L-16 | Altersabfrage: „18 oder älter“ ist optisch Primärknopf, GDD C.2.3 verlangt neutrale Abfrage | FW-03 nur als Beobachtung | Law/Design (nicht QA) |
| L-17 | Android-Zurück als Escape: Der Code liest Escape. Dass die Android-Geste so ankommt, ist eine Annahme (AZ-01) | Gilt für alle AZ-Fälle | Wird in AZ-01 am Gerät bewiesen |
| L-18 | Lagerkappe: Nahrung ist nach q05 rechnerisch über der Kappe 1000 (Anhang A); Verhalten ist nicht dokumentiert | KA-09: Wert ablesen | **NB-17-Fixrunde** (Entscheidung New Bot, 08.12.2026 06:52 MEZ): Nahrung über der Lagerkappe. Testfall KA-09 bleibt unverändert |
| L-19 | `buildings.csv` hat Spalten `base_cost_*`, die der Import **nicht liest** (`CsvImporter.cs:789`); echte Kosten stehen in `building_levels.csv`. Abweichende Werte (Steinbruch 40/60 gegen 15/25) | Plan nutzt nur `building_levels.csv`; die Spalten sind ein Verwechslungsrisiko | Lead Dev/Balancing: bereinigen oder dokumentieren |
| L-20 | ~~Zurück im Dorf (AZ-05): kein Beenden-Dialog definiert.~~ **Geschlossen** (Entscheidung New Bot, 08.12.2026 06:52 MEZ): Ein Beenden-Dialog im D2-Stil wird fürs Spielbare gebaut. Erwartung: Zurück im Dorf öffnet ihn (AZ-05, AZ-21 bis AZ-23) | Im gelesenen Stand `22b1e30` fehlt der Dialog noch | Umsetzung fürs Spielbare; Fundstelle im Code nach dem Bau nachtragen |
| L-21 | Gilde, Inventar, Post, Mehr, Shop (ab Feuer 6), Wettkampf, Events führen nur zu „folgt bald“-Meldungen; sichtbare Knöpfe ohne Funktion | Nach Fabians Regel sichtbar = Befund-Kandidat; Entscheidung steht aus | Fabian: bleiben sie in der APK am 11.12.? |
| L-22 | ~~Beenden-Dialog nicht in der Fenster-Zählung.~~ **Geschlossen** (Entscheidung New Bot, 08.12.2026 06:59 MEZ): Der Beenden-Dialog zählt als **F19**, das Soll ist damit **19 Fenster** (F01 bis F19). Testfall FW-20 | – | – |

## 13. Selbstprüfung (vor Ablage)

Geprüft am Dokument selbst (Skript beim Zusammenbau, Stand der Ablage):

| Prüfung | Ergebnis |
|---|---|
| Testfälle gesamt | 95: Testumgebung 5, Kernablauf 16, Fenster 21, Dock-Tabs 9, Android-Zurück 23, Texte lesbar 10, Smoke und Stabilität 11 (Anpassung 08.12. nach Entscheidung New Bot 06:52 MEZ: neu AZ-21, AZ-22, AZ-23, TX-10; Anpassung 2 nach Entscheidung 06:59 MEZ: neu FW-20 für F19 und FW-21 bedingt für F20) |
| Jedes Soll-Fenster F01 bis F19 hat einen Fenster-Testfall (FW-01 bis FW-18 und FW-20 für F19); das bedingte F20 hat FW-21 | ja |
| N1 bis N6 sind in einem Testfall (FW-19) gegengeprüft | ja |
| Jeder Kern-, Dock-, Zurück-, Text- und Smoke-Fall nennt ein Kriterium mit Zahl oder messbarem Zustand (mindestens eine Zahl im Kriterium) | Ohne Zahl; diese sind reine Zustandskriterien (sichtbar/nicht sichtbar, „1× Zurück“), nicht Zahlen: DT-07, AZ-02, AZ-13, AZ-17, AZ-20, TX-07, SM-10 |
| Stellen mit „ablesen“ (Wert aus dem Build, bewusst kein Sollwert erfunden) | 16 |

**Zahlen ohne Quelle:** keine absichtlich. Jede Zahl steht mit Datei, GDD-Kapitel, Auftragsvorgabe oder dem Hinweis „QA-Annahme“ da. QA-Annahmen sind: Frame-Zeit-Grenze 33,3 ms als Umsetzung von 30 fps (Umrechnung, nicht neu), Bildrate in Dorf/Karte statt „im Kampf“, Netzlos-Erwartung (SM-11), die 30 % für Wiederholung außer Nahrung und Kristallen, die Messunsicherheit der Videomessung (± 1 Bild = 16,7 ms bei 60 Bildern/s) und die Aufnahme mit `screenrecord`. Vorgaben ohne Dateiquelle: 30 s Ladegrenze, < 300 ms Dock, ≥ 12 sp, ≥ 4,5 : 1 (Auftrag) sowie ≥ 10 sp für kompakte Labels und Auto-Size-Minimum und die APK-Quelle (Entscheidungen New Bot, 08.12.2026 06:52 MEZ). QA-Festlegung: die Zuordnung eines Textes zu „Fließtext“ oder „kompaktes Label“ (Abschnitt 7).

**Nicht messbar und deshalb offen:** FPS im Kampf (keine Kampfansicht), Niederlage-Fenster, Epochenübergang, Held aufwerten, Schriftstufen, Gerät C (siehe Abschnitt 12).

**Nicht geprüft (Plan, kein Test):** Der Plan wurde ohne Unity, ohne APK und ohne Gerät erstellt. Alle erwarteten Werte stammen aus Code und Daten auf `22b1e30`; am Build können sie abweichen und sind dann Befunde.

## Anhang A. Soll-Kontostand im Kernablauf (ohne Produktion, ohne Kappung)

Nur aus `resources.csv`, `game_config.csv`, `building_levels.csv`, `tutorial_quests.csv`, `units.csv`, `campaign_levels.csv`. Reihenfolge wie KA-06 bis KA-14. Produktion der Gebäude kommt laut Δt-Regel (Abschnitt 3) dazu; **Kappung:** Nahrung, Holz, Stein 1000, Gold (Muscheln) 500, Wissen 200 (Basis, `resources.csv`). Zeilen mit Stern liegen über der Kappe; **dort gilt: abgelesenen Wert notieren** (L-18).

| Schritt | Nahrung | Holz | Stein | Gold/Muscheln | Wissen | Helden-XP | Kristalle |
|---|---|---|---|---|---|---|---|
| Start (KA-05) | 400 | 400 | 250 | 120 | 0 | 0 | 50 |
| KA-06 Häuptlingsfeuer 2 | 400 | 270 | 160 | 75 | 0 | 0 | 50 |
| KA-07 Holzfällerlager 2 | 375 | 255 | 150 | 75 | 0 | 0 | 50 |
| KA-08 q01 abholen | 525 | 455 | 150 | 75 | 0 | 0 | 50 |
| KA-09 Sammlerhütte 2 | 525 | 425 | 140 | 75 | 0 | 0 | 50 |
| KA-09 q02 abholen | 725 | 525 | 140 | 75 | 0 | 0 | 50 |
| KA-09 Steinbruch 1 (neu) | 710 | 500 | 140 | 75 | 0 | 0 | 50 |
| KA-09 q03 abholen | 710 | 700 | 290 | 75 | 0 | 0 | 50 |
| KA-09 Wohnhütte 2 | 695 | 650 | 275 | 75 | 0 | 0 | 50 |
| KA-09 q04 abholen | 845 | 800 | 375 | 75 | 0 | 0 | 50 |
| KA-09 Kriegerlager 1 (neu) | 820 | 760 | 350 | 75 | 0 | 0 | 50 |
| KA-09 q05 abholen | 1020* | 860 | 350 | 125 | 0 | 0 | 50 |
| KA-10 4× Keulenträger | 780 | 800 | 350 | 125 | 0 | 0 | 50 |
| KA-10 q06 abholen | 980 | 800 | 350 | 125 | 0 | 0 | 50 |
| KA-12 Level 1 Sieg | 1130* | 950 | 450 | 155 | 10 | 20 | 60 |
| KA-13 Level 1 Wiederholung (30 %) | 1175* | 995 | 480 | 164 | 13 | 26 | 63 |
| KA-14 q07 abholen | 1175* | 1195* | 630 | 164 | 13 | 26 | 83 |

Quellen der Posten: Kosten `building_levels.csv` (`bld_center_l2`, `bld_woodcutter_l2`, `bld_gatherer_l2`, `bld_quarry_l1`, `bld_hut_l2`, `bld_barracks_l1`), Quest-Belohnungen `tutorial_quests.csv` (q01 bis q07), Einheiten `units.csv` (`unit_club` 60 Nahrung/15 Holz), Level 1 `campaign_levels.csv` (`e1_camp_01`), Wiederholung `game_config.csv` (`repeat_loot_pct=30`), Start `resources.csv`, `game_config.csv` (`start_free_gems=50`). Die Zeile „Wiederholung“ nimmt ganzzahlig abgeschnittene 30 % jedes Postens an (nur für Nahrung und Kristalle im Automatentest belegt). Kristalle: Startwert 50 sind freie Kristalle; ob das HUD freie und bezahlte Kristalle zusammenzählt, ist am Build abzulesen.

## Anhang B. Vorlagen und Quellen für den Stil-Vergleich (Punkt F)

Die Vorlagen liegen auf der Box unter `/workspace/codex_jobs/spielbar/p2/out/` (nicht im Repo).

| Vorlage | Fenster |
|---|---|
| `01_start_altersabfrage.png` | F02, F03 |
| `02_dorf_hud.png` | F04 |
| `03_bauen.png` | F07 |
| `04_ausbauen.png`, `04b_ausbauen_gesperrt.png` | F06 |
| `05_helden_liste.png` | F08 |
| `06_helden_detail.png` | F09 |
| `07_karte_kampagne.png` | F11 |
| `08_ergebnis_sieg.png`, `08b_ergebnis_niederlage.png` | F14 (Sieg, Niederlage) |
| `09_quests_haupt.png`, `09b_quests_tutorial.png` | F15 |
| `09c_quest_detail.png` | F16 |
| ohne Vorlage | F01, F05, F10, F12, F13, F17, F18, F19 (Beenden-Dialog), F20 (Kampfansicht, bedingt), F14 Wiederholung (L-12) |

Stilregeln: `team/art/GUELTIG.md`, `team/art/ui-kit/menus_v3/vorlage_D2.md` (Palette, Listenende 220 px, Tippfläche 120 px).

## Anhang C. Kontrast aus Screenshot messen

```python
# Aufruf: python kontrast.py shot.png x_text y_text x_bg y_bg
import sys
from PIL import Image
def lin(c):
    c /= 255
    return c/12.92 if c <= 0.03928 else ((c+0.055)/1.055)**2.4
def lum(rgb):
    r, g, b = rgb[:3]
    return 0.2126*lin(r) + 0.7152*lin(g) + 0.0722*lin(b)
im = Image.open(sys.argv[1]).convert("RGB")
t = im.getpixel((int(sys.argv[2]), int(sys.argv[3])))
b = im.getpixel((int(sys.argv[4]), int(sys.argv[5])))
l1, l2 = sorted((lum(t), lum(b)), reverse=True)
print("Text", t, "Hintergrund", b, "Kontrast %.2f:1" % ((l1+0.05)/(l2+0.05)))
```

Text-Pixel in der Mitte eines dicken Buchstabenstrichs wählen (nicht am Rand, wegen Kantenglättung), Hintergrund-Pixel im Textbereich direkt neben dem Buchstaben, bei Verläufen an der ungünstigsten Stelle. Screenshot nur als PNG (`adb exec-out screencap -p`).

## Anhang D. Vorab aus dem Code erwartete Befunde (nicht am Build bestätigt)

| Nr | Erwartung | Testfall |
|---|---|---|
| E-01 | Zurück im Dorf: im gelesenen Code kein Beenden-Dialog. Die Erwartung ist jetzt der Dialog (Entscheidung New Bot, 08.12. 06:52 MEZ); fehlt er in der APK, ist das ein Befund | AZ-05, AZ-21 bis AZ-23 |
| E-02 | Zurück in der Aufstellungsvorschau landet im Dorf, nicht auf der Karte. NB-17-Fixrunde (New Bot, 08.12. 06:52 MEZ) | AZ-13 |
| E-03 | Zurück im Quest-Detail schließt das ganze Board, der Pfeil nur das Detail | AZ-16 |
| E-04 | Texte unter den harten Schwellen (Fließtext 36 px, kompakte Labels und Auto-Size-Minimum 30 px): Stellen in 7.1, z. B. Auto-Size-Minima 8 bis 20 | TX-01, TX-10 |
| E-05 | Startbild und Info-Panel mit `hud_c_`-Sprites und eigener Farbe. NB-17-Fixrunde (New Bot, 08.12. 06:52 MEZ) | FW-02 |
| E-06 | Lager-Fenster ohne X-Knopf | FW-05 |
| E-07 | Quest-Board öffnet auf Tab „Haupt“ (leer), aktive Quest liegt unter „Tutorial“ | KA-08, FW-15 |
| E-08 | Armee-Reiter „Truppen/Aufstellung/Konter“ nur als Strings, nicht gebaut | FW-10 |
| E-09 | Nahrung nach q05 über der Kappe 1000. NB-17-Fixrunde (New Bot, 08.12. 06:52 MEZ) | KA-09 |
| E-10 | Keine Kampfansicht. NB-17-Fixrunde (New Bot, 08.12. 06:52 MEZ) | KA-11 |
| E-11 | Sieben „folgt bald“-Funktionen sichtbar | FW-18, L-21 |
| E-12 | Seiten werden nach dem Dorf verteilt gebaut (P4i): erster Wechsel kann länger dauern | DT-09 |

## Anhang E. Kurzbefehle (adb, Windows)

```
adb devices
adb install -r Epodarien-<...>.apk
adb shell pm clear com.epodarien.prototype            (frischer Spielstand)
adb shell am force-stop com.epodarien.prototype
adb shell cmd package resolve-activity --brief com.epodarien.prototype
adb exec-out screencap -p > shot.png
adb shell screenrecord --time-limit 60 /sdcard/rec.mp4
adb shell wm size & adb shell wm density              (Auflösung/dpi prüfen)
adb shell getprop ro.build.version.release & adb shell getprop ro.build.version.sdk
```

---

**Kostenzeile:** 0 € (kein Codex, kein Unity, nur Lesen und Schreiben auf der Box) · Beginn Di 08.12.2026 06:31 MEZ · Ende Di 08.12.2026 06:51 MEZ (Fertigstellung des Plans bis zum Commit).

**Kostenzeile (Anpassung nach Entscheidung New Bot 08.12. 06:52 MEZ):** 0 € (kein Codex, kein Unity, nur Lesen und Schreiben auf der Box) · Beginn Di 08.12.2026 06:55 MEZ · Ende Di 08.12.2026 06:58 MEZ (Fertigstellung der Anpassung bis zum Commit).

**Kostenzeile (Anpassung 2 nach Entscheidung New Bot 08.12. 06:59 MEZ):** 0 € (kein Codex, kein Unity, nur Lesen und Schreiben auf der Box) · Beginn Di 08.12.2026 06:59 MEZ · Ende Di 08.12.2026 07:00 MEZ (Fertigstellung der Anpassung bis zum Commit).
