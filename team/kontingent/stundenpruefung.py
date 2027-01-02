#!/usr/bin/env python3
"""Stündliche Grok-Kontingentprüfung (deterministisch, billig).

Aufruf: stundenpruefung.py <wochen_prozent> "<Bot1 43>,<Bot2 22>,<Bot3 17>" [--dry-run] [--dir PFAD] [--now ISO]
Ausgabe: genau STILL oder Zeilen  AN:<newbot|top3>|<Text>
"""
import datetime as dt
import json
import os
import re
import subprocess
import sys
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Europe/Berlin")
TAGESBUDGET = 14.0
# Bis Reset 31.12.2026 09:43 bremst das Tagesbudget nicht (Fabian 30.12.2026 10:31 über Grok Bot / New Bot).
TAGESBUDGET_PAUSE_BIS = dt.datetime(2026, 12, 31, 9, 43, tzinfo=ZoneInfo("Europe/Berlin"))
# Nachtgrenze 07–22 aufgehoben (Fabian 24.12. 00:26: „DU LÄSST JETZT ALLES LAUFEN“).
NACHTREGEL_AKTIV = False
# Vor dem Reset melden, wenn noch viel ungenutzt ist: letzte 24 h und mindestens 20 Pp offen, einmal je Zyklus.
# Verlängerter Sparbetrieb bis Reset Do 07.01.2027 09:43 (New Bot 02.01.2027 08:13):
# Ziel höchstens ca. 7 Pp pro Tag, nur bei Überschreitung warnen.
SPAR_BIS = dt.datetime(2027, 1, 7, 9, 43, tzinfo=ZoneInfo("Europe/Berlin"))
SPAR_TAG_PP = 7.0
UNGENUTZT_FENSTER_H = 24.0
UNGENUTZT_MIN_PP = 20.0
LOCK = "/tmp/codex_start.lock"
LOCK_DAUERHAFT_S = 120  # Lock länger als 2 min gehalten = dauerhaft
RESET_WD, RESET_H, RESET_M = 3, 9, 43  # Donnerstag 09:43


def fnum(x):
    return float(str(x).strip().replace(",", "."))


def d(x, n=1):
    return f"{x:.{n}f}".replace(".", ",")


def parse_top3(s):
    out = []
    for part in (s or "").split(","):
        part = part.strip()
        if not part:
            continue
        m = re.match(r"^(.*?)\s+(\d+(?:[.,]\d+)?)\s*%?$", part)
        out.append((m.group(1).strip(), fnum(m.group(2))) if m else (part, None))
    return out


def top3_text(top3):
    if not top3:
        return "Top-3 unbekannt"
    return ", ".join(n + (f" ({d(p, 0)} %)" if p is not None else "") for n, p in top3)


def read(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return None


def write(path, text):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, path)


def last_reset(now):
    cand = now.replace(hour=RESET_H, minute=RESET_M, second=0, microsecond=0)
    cand -= dt.timedelta(days=(now.weekday() - RESET_WD) % 7)
    if cand > now:
        cand -= dt.timedelta(days=7)
    return cand


def wochen_obergrenze(now):
    reset = last_reset(now)
    tage = (now.date() - reset.date()).days + 1
    # Sonntag 22:00 nach dem Reset
    so = reset + dt.timedelta(days=(6 - reset.weekday()) % 7)
    so22 = so.replace(hour=22, minute=0, second=0, microsecond=0)
    kappe = 75.0 if now <= so22 else 100.0
    return min(TAGESBUDGET * tage, kappe), tage


def stundenplan(now):
    h = now.hour + now.minute / 60 + now.second / 3600
    if h < 7:
        return 0.0
    if h >= 22:
        return TAGESBUDGET
    return TAGESBUDGET * (h - 7) / 15


def codex_jobs():
    try:
        ps = subprocess.run(["ps", "-eo", "pid,ppid,lstart,cmd"], capture_output=True, text=True).stdout
    except Exception as e:  # noqa
        return None, str(e)
    jobs = []
    for line in ps.splitlines():
        if re.search(r"nodejs/node .*codex exec", line) and "grep" not in line:
            parts = line.split(None, 7)
            if len(parts) < 8:
                continue
            pid, ppid = int(parts[0]), int(parts[1])
            try:
                start = dt.datetime.strptime(" ".join(parts[2:7]), "%a %b %d %H:%M:%S %Y").replace(tzinfo=TZ)
            except ValueError:
                continue
            try:
                cwd = os.readlink(f"/proc/{pid}/cwd")
            except OSError:
                cwd = "?"
            try:
                with open(f"/proc/{ppid}/cmdline", "rb") as f:
                    parent = " ".join(f.read().replace(b"\0", b" ").decode("utf-8", "replace").split())
            except OSError:
                parent = "?"
            jobs.append({"pid": pid, "ppid": ppid, "start": start.isoformat(), "cwd": cwd,
                         "parent": parent[:220], "cmd": parts[7][:160]})
    return jobs, None


def lock_halter():
    """PIDs, die /tmp/codex_start.lock per flock halten (über /proc/locks)."""
    try:
        st = os.stat(LOCK)
    except FileNotFoundError:
        return []
    key = f"{os.major(st.st_dev):02x}:{os.minor(st.st_dev):02x}:{st.st_ino}"
    pids = []
    txt = read("/proc/locks") or ""
    for line in txt.splitlines():
        p = line.split()
        if len(p) >= 6 and p[1] == "FLOCK" and p[5] == key:
            pids.append(int(p[4]))
    return pids


def job_name(j):
    cwd = j.get("cwd", "?")
    return "/".join(cwd.rstrip("/").split("/")[-2:]) if cwd != "?" else f"PID {j['pid']}"


def main():
    args = sys.argv[1:]
    dry = "--dry-run" in args
    no_codex = "--no-codex" in args
    opt = {}
    pos = []
    i = 0
    while i < len(args):
        a = args[i]
        if a in ("--dir", "--now", "--lock"):
            opt[a] = args[i + 1]
            i += 2
            continue
        if a.startswith("--"):
            i += 1
            continue
        pos.append(a)
        i += 1
    if not pos:
        print("Aufruf: stundenpruefung.py <wochen_prozent> \"<Top-3>\" [--dry-run] [--dir PFAD] [--now ISO]", file=sys.stderr)
        return 2
    global LOCK
    LOCK = opt.get("--lock", LOCK)
    base = opt.get("--dir", os.path.dirname(os.path.abspath(__file__)))
    now = dt.datetime.fromisoformat(opt["--now"]).astimezone(TZ) if "--now" in opt else dt.datetime.now(TZ)
    aktuell = fnum(pos[0])
    top3 = parse_top3(pos[1] if len(pos) > 1 else "")
    namen = [n for n, _ in top3]
    heute = now.date().isoformat()
    P = lambda n: os.path.join(base, n)

    # --- Stundenwert lesen ---
    letzter_wert, letzte_zeit = None, None
    sw = read(P("grok_stundenwert.txt"))
    if sw and sw.split():
        t = sw.split()
        try:
            letzte_zeit = dt.datetime.fromisoformat(t[0]).astimezone(TZ)
            letzter_wert = fnum(t[1])
        except (ValueError, IndexError):
            pass
    reset = letzter_wert is not None and aktuell < letzter_wert - 1e-9

    # --- Tagesstart ---
    ts = (read(P("grok_tagesstart.txt")) or "").strip()
    ts_parts = ts.split()
    ts_datum = ts_parts[0] if ts_parts else None
    vermerke = " ".join(ts_parts[2:]) if len(ts_parts) > 2 else ""
    try:
        tagesstart = fnum(ts_parts[1]) if len(ts_parts) > 1 else aktuell
    except ValueError:
        tagesstart = aktuell
    schwellen_leeren = False
    if reset:
        tagesstart, ts_datum, vermerke = 0.0, heute, ""
        schwellen_leeren = True
    elif ts_datum != heute:
        tagesstart, ts_datum, vermerke = aktuell, heute, ""
    neuer_tagesstart = f"{heute} {tagesstart:.1f}" + (f" {vermerke}" if vermerke else "") + "\n"

    tagesverbrauch = max(0.0, aktuell - tagesstart)
    tempo = None
    if letzter_wert is not None and letzte_zeit is not None and not reset:
        std = (now - letzte_zeit).total_seconds() / 3600
        if std > 0.01:
            tempo = (aktuell - letzter_wert) / std

    # --- State ---
    st_raw = read(P("stundenpruefung_state.json"))
    state = json.loads(st_raw) if st_raw else {}
    tag = state.setdefault("tage", {})
    if reset:
        tag = {}
        state["tage"] = tag
        state.pop("zyklus_meldungen", None)
    heute_state = tag.setdefault(heute, {})
    # alte Tage aufräumen (nur heute und gestern behalten)
    gestern = (now.date() - dt.timedelta(days=1)).isoformat()
    for k in list(tag):
        if k not in (heute, gestern):
            del tag[k]
    schwellen = "" if schwellen_leeren else (read(P("grok_schwellen.txt")) or "")
    schw_neu = []

    out = []
    t3 = top3_text(top3)

    # Sparbetrieb bis SPAR_BIS: nur Überschreitungen melden
    spar = now < SPAR_BIS
    if spar:
        if tagesverbrauch > SPAR_TAG_PP and "sp7" not in heute_state:
            out.append(f"AN:newbot|Sparbetrieb-Ziel überschritten: Tagesverbrauch {d(tagesverbrauch)} Pp, Ziel höchstens {d(SPAR_TAG_PP)} Pp (Stand {now:%H:%M}), Woche {d(aktuell)} %. Größte Verbraucher: {t3}.")
            heute_state["sp7"] = now.isoformat()
        so22 = last_reset(now) + dt.timedelta(days=3)
        so22 = so22.replace(hour=22, minute=0, second=0, microsecond=0)
        if aktuell >= 75.0 and now < so22 and "sp75" not in state.get("spar_marken", []):
            out.append(f"AN:newbot|Grok-Woche bei {d(aktuell)} %, Grenze 75 % bis So 22:00 überschritten. Größte Verbraucher: {t3}.")
            state.setdefault("spar_marken", []).append("sp75")

    # b) Stundenplan
    tagesbudget_aktiv = now >= TAGESBUDGET_PAUSE_BIS and not spar
    soll = stundenplan(now)
    abstand = tagesverbrauch - soll
    if tagesbudget_aktiv and abstand > 2.0:
        melden = False
        if "b" not in heute_state:
            melden = True
        elif abstand >= heute_state.get("b_abstand", 0.0) + 2.0 - 1e-9:
            melden = True
        if melden:
            if tempo is not None and tempo > 0.05 and tagesverbrauch < TAGESBUDGET:
                ende = now + dt.timedelta(hours=(TAGESBUDGET - tagesverbrauch) / tempo)
                hoch = f"bei {d(tempo)} Pp/h wäre das Tagesbudget 14 Pp gegen {ende:%H:%M} erreicht"
            elif tagesverbrauch >= TAGESBUDGET:
                hoch = "das Tagesbudget 14 Pp ist bereits erreicht"
            else:
                hoch = "Hochrechnung nicht möglich (kein Tempo seit letztem Stundenwert)"
            wieder = " (erneut, Abstand weiter gewachsen)" if "b" in heute_state else ""
            out.append(f"AN:newbot|Stundenplan überschritten{wieder}: Tagesverbrauch {d(tagesverbrauch)} Pp, Plan {d(soll)} Pp um {now:%H:%M} (+{d(abstand)} Pp); {hoch}. Größte Verbraucher: {t3} – bitte auf Codex verlagern.")
            heute_state["b"] = now.isoformat()
            heute_state["b_abstand"] = round(abstand, 2)

    # w10
    if tagesbudget_aktiv and tagesverbrauch >= 10.0 and "w10" not in heute_state:
        out.append(f"AN:newbot|Frühwarnung: Tagesverbrauch {d(tagesverbrauch)} von 14 Pp (Stand {now:%H:%M}). Größte Verbraucher: {t3} – bitte Inhaltsarbeit auf Codex legen.")
        heute_state["w10"] = now.isoformat()

    # s12: nur an New Bot, kein direkter Stopp (New Bot 29.12.2026 14:14)
    if tagesbudget_aktiv and tagesverbrauch >= 12.0 and "s12" not in heute_state:
        if tagesverbrauch < TAGESBUDGET:
            out.append(f"AN:newbot|Tagesbudget fast erreicht: Tagesverbrauch {d(tagesverbrauch)} von 14 Pp (Stand {now:%H:%M}). Größte Verbraucher: {t3} – bitte Inhaltsarbeit auf Codex legen.")
        heute_state["s12"] = now.isoformat()

    # a14
    if tagesbudget_aktiv and tagesverbrauch >= 14.0 and "a14" not in heute_state:
        txt = f"Tagesbudget erreicht (Tagesverbrauch {d(tagesverbrauch)} Pp), Sparbetrieb bis morgen 07:00."
        out.append(f"AN:newbot|{txt} Größte Verbraucher: {t3}.")
        out.append(f"AN:top3|Top-3 ({t3}): {txt} Nur Dringendes und Fabians direkte Aufträge, Inhaltsarbeit auf Codex legen. Die Umsetzung der freigegebenen Bildschirme (FR-015) läuft weiter (New Bot 29.12.).")
        heute_state["a14"] = now.isoformat()

    # c) Wochen-Obergrenze
    og, _ = wochen_obergrenze(now)
    if not spar and aktuell > og + 1e-9 and "c" not in heute_state:
        out.append(f"AN:newbot|Überzug Wochen-Obergrenze: Grok {d(aktuell)} % bei Obergrenze {d(og)} % (+{d(aktuell - og)} Pp). Größte Verbraucher: {t3}.")
        heute_state["c"] = now.isoformat()

    # d) 50 % vor Samstag / 90 %
    schw_tokens = schwellen.split()
    reset_dt = last_reset(now)
    sa = reset_dt + dt.timedelta(days=(5 - reset_dt.weekday()) % 7)
    sa = sa.replace(hour=0, minute=0, second=0, microsecond=0)
    if sa <= reset_dt:
        sa += dt.timedelta(days=7)
    if aktuell >= 50.0 and now < sa and "d50" not in schw_tokens:
        out.append(f"AN:newbot|Grok-Woche bei {d(aktuell)} % vor Samstag 00:00 (Schwelle 50 %). Größte Verbraucher: {t3}.")
        schw_neu.append("d50")
    if aktuell >= 90.0 and "d90" not in schw_tokens:
        out.append(f"AN:newbot|Grok-Woche bei {d(aktuell)} % (Schwelle 90 %). Größte Verbraucher: {t3}.")
        schw_neu.append("d90")

    # u) Viel Kontingent ungenutzt vor dem Reset
    naechster_reset = last_reset(now) + dt.timedelta(days=7)
    rest_h = (naechster_reset - now).total_seconds() / 3600.0
    offen = 100.0 - aktuell
    zyklus = last_reset(now).isoformat(timespec="minutes")
    if 0 < rest_h <= UNGENUTZT_FENSTER_H and offen >= UNGENUTZT_MIN_PP and state.get("ungenutzt_zyklus") != zyklus:
        out.append(f"AN:newbot|Vor dem Reset noch viel ungenutzt: Grok {d(aktuell)} % verbraucht, {d(offen)} % offen. Reset {naechster_reset:%d.%m. %H:%M} (in {d(rest_h)} h). Größte Verbraucher: {t3}.")
        state["ungenutzt_zyklus"] = zyklus

    # t) Top-3
    alt = state.get("top3")
    if not spar and alt is not None and namen and namen != alt:
        out.append(f"AN:newbot|Top-3-Verbraucher geändert: jetzt {t3} (vorher: {', '.join(alt)}).")
    if namen:
        state["top3"] = namen

    # f) Codex
    if not no_codex:
        jobs, err = codex_jobs()
        if jobs is None:
            out.append(f"AN:newbot|Codex-Prüfung nicht möglich: {err}")
        else:
            letzte_pruefung = state.get("codex_zeit")
            lp = dt.datetime.fromisoformat(letzte_pruefung) if letzte_pruefung else letzte_zeit
            bekannt = set(state.get("codex_pids", []))
            nachtl = state.setdefault("nacht", {})
            for j in sorted(jobs, key=lambda x: x["start"]):
                st = dt.datetime.fromisoformat(j["start"])
                neu = lp is not None and st > lp and j["pid"] not in bekannt
                if neu:
                    vorher = sum(1 for o in jobs if o["pid"] != j["pid"] and dt.datetime.fromisoformat(o["start"]) < st)
                    if vorher >= 3:
                        out.append(f"AN:newbot|Codex-Verstoß: Job {job_name(j)} (PID {j['pid']}) startete {st:%H:%M}, während schon {vorher} Jobs liefen. Ordner {j['cwd']}; Starter-Hinweis (Elternprozess): {j['parent'][:150]}")
                if NACHTREGEL_AKTIV and (now.hour >= 22 or now.hour < 7):
                    nacht_key = (now.date() if now.hour >= 22 else now.date() - dt.timedelta(days=1)).isoformat()
                    key = f"{nacht_key}:{j['pid']}:{j['start']}"
                    if key not in nachtl:
                        out.append(f"AN:newbot|Codex-Nachtjob: {job_name(j)} (PID {j['pid']}) läuft um {now:%H:%M} (Start {st:%d.%m. %H:%M}); große Jobs nur 07–22 Uhr. Ordner {j['cwd']}; Starter-Hinweis: {j['parent'][:150]}")
                        nachtl[key] = now.isoformat()
            for k in list(nachtl):
                if k.split(":")[0] < gestern:
                    del nachtl[k]
            state["codex_pids"] = [j["pid"] for j in jobs]
            state["codex_zeit"] = now.isoformat()
        # Lock
        halter = lock_halter()
        gesehen = state.get("lock", {})
        neu_gesehen = {}
        for pid in halter:
            seit = gesehen.get(str(pid), now.isoformat())
            neu_gesehen[str(pid)] = seit
            dauer = (now - dt.datetime.fromisoformat(seit)).total_seconds()
            gemeldet = gesehen.get("gemeldet_" + str(pid))
            if dauer >= LOCK_DAUERHAFT_S and not gemeldet:
                try:
                    with open(f"/proc/{pid}/cmdline", "rb") as f:
                        cmd = " ".join(f.read().replace(b"\0", b" ").decode("utf-8", "replace").split())
                except OSError:
                    cmd = "?"
                try:
                    cwd = os.readlink(f"/proc/{pid}/cwd")
                except OSError:
                    cwd = "?"
                out.append(f"AN:newbot|Codex-Verstoß: /tmp/codex_start.lock wird seit mindestens {gesehen.get(str(pid), '')[11:16]} dauerhaft von PID {pid} gehalten (Ordner {cwd}): {cmd[:150]}")
                neu_gesehen["gemeldet_" + str(pid)] = now.isoformat()
            elif gemeldet:
                neu_gesehen["gemeldet_" + str(pid)] = gemeldet
        state["lock"] = neu_gesehen

    # --- Schreiben ---
    if not dry:
        write(P("grok_stundenwert.txt"), f"{now.isoformat(timespec='seconds')} {aktuell}\n")
        write(P("grok_tagesstart.txt"), neuer_tagesstart)
        if schwellen_leeren or schw_neu:
            basis = "" if schwellen_leeren else schwellen
            if basis and not basis.endswith("\n"):
                basis += "\n"
            write(P("grok_schwellen.txt"), basis + "".join(f"{heute} {s}\n" for s in schw_neu))
        state["letzter_lauf"] = now.isoformat(timespec="seconds")
        write(P("stundenpruefung_state.json"), json.dumps(state, ensure_ascii=False, indent=1) + "\n")

    print("\n".join(out) if out else "STILL")
    return 0


if __name__ == "__main__":
    sys.exit(main())
