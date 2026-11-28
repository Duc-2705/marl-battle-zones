"""Plan, launch, poll and download parallel Kaggle experiments."""
import argparse
import atexit
import json
import os
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kaggle_accounts import load_accounts, run as kaggle_run  # noqa: E402
from experiment_specs import DEFAULT_EXP, EXPERIMENTS, CONTROLS  # noqa: E402
from experiment_report import summarize, build_report  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
EXP_ROOT = ROOT / "experiments"
STATE_PATH = EXP_ROOT / "state.json"
LOG_PATH = EXP_ROOT / "runner.log"
REPORT_PATH = ROOT / "reports" / "experiments.md"
LOCK_PATH = EXP_ROOT / "runner.lock"
NOTEBOOK = {"mappo": ROOT / "notebooks" / "A_policy_based.ipynb",
            "vdn": ROOT / "notebooks" / "A_value_based.ipynb"}
DATASET = "kimanh2002/battle-zones"
MODEL = "kimanh2002/base-policy/pytorch/state3/1"
MAX_ACTIVE = 2
POLL_SECONDS = 60
EXCLUDED_ACCOUNTS = {"ducnehehe"}  # no GPU / no internet in kernels


def log(msg):
    EXP_ROOT.mkdir(parents=True, exist_ok=True)
    line = f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {msg}"
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line, flush=True)


def slug(algo, tag):
    s = f"a-{'policy' if algo == 'mappo' else 'value'}-{tag}".lower().replace("_", "-")
    return s[:50]


def redact(text, key):
    return (text or "").replace(key, "***")


def _pid_alive(pid):
    if os.name == "nt":
        import ctypes
        handle = ctypes.windll.kernel32.OpenProcess(0x1000, False, int(pid))
        if handle:
            ctypes.windll.kernel32.CloseHandle(handle)
            return True
        return False
    try:
        os.kill(int(pid), 0)
        return True
    except OSError:
        return False


def acquire_lock():
    if LOCK_PATH.is_file():
        try:
            pid = int(LOCK_PATH.read_text(encoding="utf-8").strip())
        except Exception:  # noqa: BLE001
            pid = None
        if pid and _pid_alive(pid):
            raise SystemExit(f"experiment runner already running (pid {pid})")
    EXP_ROOT.mkdir(parents=True, exist_ok=True)
    LOCK_PATH.write_text(str(os.getpid()), encoding="utf-8")


def release_lock():
    try:
        LOCK_PATH.unlink()
    except OSError:
        pass


def load_state():
    if STATE_PATH.is_file():
        return json.loads(STATE_PATH.read_text(encoding="utf-8"))
    return None


def save_state(state):
    EXP_ROOT.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(state, indent=2), encoding="utf-8")


def build_notebook(algo, exp, out_dir):
    nb = json.loads(NOTEBOOK[algo].read_text(encoding="utf-8"))
    line = "EXP = " + repr(exp)
    replaced = 0
    for cell in nb.get("cells", []):
        if cell.get("cell_type") != "code":
            continue
        src = cell.get("source", [])
        for i, l in enumerate(src):
            if l.startswith("EXP = {"):
                src[i] = line + "\n"
                replaced += 1
    if replaced != 1:
        raise RuntimeError(f"{algo}: replaced {replaced} EXP lines (expected 1)")
    name = "A_policy_based.ipynb" if algo == "mappo" else "A_value_based.ipynb"
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    (Path(out_dir) / name).write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
    return name


def write_metadata(algo, tag, account, code_file, out_dir):
    meta = {
        "id": f"{account}/{slug(algo, tag)}",
        "title": slug(algo, tag),
        "code_file": code_file,
        "language": "python",
        "kernel_type": "notebook",
        "is_private": True,
        "enable_gpu": True,
        "enable_tpu": False,
        "enable_internet": True,
        "machine_shape": "",
        "dataset_sources": [DATASET],
        "competition_sources": [],
        "kernel_sources": [],
        "model_sources": [MODEL],
    }
    (Path(out_dir) / "kernel-metadata.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")


def plan(force=False):
    if STATE_PATH.is_file() and not force:
        raise SystemExit("state.json exists; use --force to replan")
    state = {"created": time.strftime("%Y-%m-%d %H:%M:%S"), "accounts": [], "experiments": {}}
    for spec in EXPERIMENTS:
        exp = dict(DEFAULT_EXP)
        exp.update(spec["overrides"])
        key = f"{spec['algo']}_{spec['tag']}"
        d = EXP_ROOT / key
        code = build_notebook(spec["algo"], exp, d)
        state["experiments"][key] = {
            "algo": spec["algo"], "tag": spec["tag"], "desc": spec["desc"], "exp": exp,
            "dir": str(d), "code_file": code, "status": "pending",
            "account": None, "kernel_id": None, "pushed_at": None,
            "result": None, "summary": None, "error": None, "download_tries": 0,
        }
        log(f"planned {key} exp={json.dumps(exp)}")
    save_state(state)
    return state


def working_accounts():
    out = []
    for acc in load_accounts():
        if acc[0] in EXCLUDED_ACCOUNTS:
            log(f"account {acc[0]}: excluded")
            continue
        r = None
        for attempt in range(3):
            try:
                r = kaggle_run(acc, ["quota"])
            except Exception as e:  # noqa: BLE001
                log(f"account {acc[0]}: {type(e).__name__} (try {attempt + 1})")
                r = None
            if r is not None and r.returncode == 0:
                break
            time.sleep(5)
        if r is not None and r.returncode == 0:
            out.append(acc)
            log(f"account {acc[0]}: available")
        else:
            # Quota checks are dynamically rate-limited; keep the account and let push decide.
            out.append(acc)
            log(f"account {acc[0]}: quota check unavailable, using anyway")
    return out


def push(entry, tag, account):
    short = entry.get("tag", tag)
    write_metadata(entry["algo"], short, account[0], entry["code_file"], entry["dir"])
    try:
        r = kaggle_run(account, ["kernels", "push", "-p", entry["dir"]], timeout=900)
    except Exception as e:  # noqa: BLE001
        entry.update(status="error", error=f"push {type(e).__name__}")
        return False
    text = (r.stdout or "") + (r.stderr or "")
    if r.returncode == 0 and "successfully pushed" in text.lower():
        m = re.search(r"https://www\.kaggle\.com/code/([^/\s]+)/([^/\s]+)", text)
        kid = f"{m.group(1)}/{m.group(2)}" if m else f"{account[0]}/{slug(entry['algo'], short)}"
        entry.update(status="running", account=account[0], kernel_id=kid,
                     pushed_at=time.time(), error=None, retry_at=0)
        log(f"pushed {tag} -> {kid}")
        return True
    if "maximum batch gpu session count" in text.lower():
        entry.update(status="pending", error="session limit, retry later",
                     retry_at=time.time() + 600)
        log(f"session limit {tag}; retry in 10 min")
        return False
    entry.update(status="error", error=redact(text, account[1])[-300:])
    log(f"push failed {tag}: {entry['error'][:120]}")
    return False


def poll_status(entry, account):
    try:
        r = kaggle_run(account, ["kernels", "status", entry["kernel_id"]], timeout=180)
    except Exception as e:  # noqa: BLE001
        return "running", type(e).__name__
    text = ((r.stdout or "") + (r.stderr or "")).upper()
    if "COMPLETE" in text:
        return "complete", ""
    if any(k in text for k in ("ERROR", "FAILED", "CANCEL")):
        return "error", text[-200:]
    return "running", ""


def download(entry, account):
    outdir = Path(entry["dir"]) / "output"
    outdir.mkdir(parents=True, exist_ok=True)
    try:
        kaggle_run(account, ["kernels", "output", entry["kernel_id"], "-p", str(outdir)], timeout=900)
    except Exception as e:  # noqa: BLE001
        log(f"download error {entry['kernel_id']}: {type(e).__name__}")
    p = outdir / "results_A.json"
    if not p.is_file():
        return False
    results = json.loads(p.read_text(encoding="utf-8"))
    entry["result"] = results
    entry["summary"] = summarize(results)
    entry["status"] = "complete"
    entry["error"] = None
    log(f"downloaded {entry['kernel_id']} best_S_B={entry['summary'].get('best_sb')}")
    return True


def controls():
    out = []
    for tag, algo, rel, desc in CONTROLS:
        p = ROOT / rel
        if p.is_file():
            res = json.loads(p.read_text(encoding="utf-8"))
            out.append((tag, algo, desc, res.get("experiment_config", DEFAULT_EXP), summarize(res)))
    return out


def report(state):
    build_report(state, controls(), None, REPORT_PATH)
    log(f"report -> {REPORT_PATH}")


def push_one():
    state = load_state() or plan()
    accounts = working_accounts()
    if not accounts:
        raise SystemExit("no working accounts")
    state["accounts"] = [[u, ""] for u, _ in accounts]
    for tag, e in state["experiments"].items():
        if e["status"] == "pending":
            if push(e, tag, accounts[0]):
                save_state(state); report(state)
                return
    save_state(state)
    log("no pending experiment")


def run_loop(poll_seconds=POLL_SECONDS):
    acquire_lock()
    atexit.register(release_lock)
    state = load_state()
    if state is None:
        state = plan()
    accounts = working_accounts()
    if not accounts:
        raise SystemExit("no working accounts")
    by_user = {u: (u, k) for u, k in accounts}
    state["accounts"] = [[u, ""] for u, _ in accounts]
    active = {u: 0 for u, _ in accounts}
    for e in state["experiments"].values():
        if e["status"] in ("running", "queued") and e["account"] in active:
            active[e["account"]] += 1

    while True:
        for tag, e in state["experiments"].items():
            if e["status"] != "pending":
                continue
            if e.get("retry_at", 0) > time.time():
                continue
            cands = [u for u in active if active[u] < MAX_ACTIVE]
            if not cands:
                break
            u = min(cands, key=lambda x: active[x])
            if push(e, tag, by_user[u]):
                active[u] += 1
            report(state); save_state(state)

        for tag, e in state["experiments"].items():
            if e["status"] not in ("running", "queued"):
                continue
            acc = by_user.get(e["account"])
            if acc is None:
                continue
            st, info = poll_status(e, acc)
            if st == "complete":
                if download(e, acc):
                    active[e["account"]] -= 1
                    report(state); save_state(state)
                else:
                    e["download_tries"] = e.get("download_tries", 0) + 1
                    if e["download_tries"] >= 5:
                        e["status"] = "error"; e["error"] = "output download failed"
                        active[e["account"]] -= 1
            elif st == "error":
                e["status"] = "error"; e["error"] = info[:200]
                download(e, acc)  # grab logs if any
                active[e["account"]] -= 1
        report(state); save_state(state)

        terminal = all(e["status"] in ("complete", "error", "skipped")
                       for e in state["experiments"].values())
        if terminal:
            log("all experiments finished")
            break
        time.sleep(poll_seconds)


def add_missing():
    state = load_state()
    if state is None:
        raise SystemExit("no state")
    added = {}
    for spec in EXPERIMENTS:
        key = f"{spec['algo']}_{spec['tag']}"
        if key in state["experiments"]:
            continue
        exp = dict(DEFAULT_EXP)
        exp.update(spec["overrides"])
        d = EXP_ROOT / key
        code = build_notebook(spec["algo"], exp, d)
        added[key] = {
            "algo": spec["algo"], "tag": spec["tag"], "desc": spec["desc"], "exp": exp,
            "dir": str(d), "code_file": code, "status": "pending",
            "account": None, "kernel_id": None, "pushed_at": None,
            "result": None, "summary": None, "error": None, "download_tries": 0,
            "retry_at": 0,
        }
        log(f"added {key} exp={json.dumps(exp)}")
    if added:
        state["experiments"] = {**added, **state["experiments"]}
        save_state(state)
        report(state)
    log(f"added {len(added)} experiments")


def requeue_errors():
    state = load_state()
    if state is None:
        raise SystemExit("no state")
    n = 0
    for e in state["experiments"].values():
        if e["status"] == "error":
            e.update(status="pending", account=None, kernel_id=None, pushed_at=None,
                     result=None, summary=None, error=None, download_tries=0, retry_at=0)
            n += 1
    save_state(state)
    report(state)
    log(f"requeued {n} experiments")


def status():
    state = load_state()
    if state is None:
        print("no state")
        return
    for tag, e in state["experiments"].items():
        sb = e.get("summary", {}).get("best_sb") if e.get("summary") else None
        print(f"{tag:16s} {e['algo']:5s} {e['status']:9s} "
              f"{e.get('account') or '-':12s} {('%.3f' % sb) if sb is not None else '-'}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--push-one", action="store_true")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--requeue-errors", action="store_true")
    ap.add_argument("--add-missing", action="store_true")
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--poll-seconds", type=int, default=POLL_SECONDS)
    args = ap.parse_args()
    if args.plan:
        plan(force=args.force)
    elif args.push_one:
        push_one()
    elif args.run:
        run_loop(args.poll_seconds)
    elif args.report:
        state = load_state()
        if state is None:
            raise SystemExit("no state")
        report(state)
    elif args.requeue_errors:
        requeue_errors()
    elif args.add_missing:
        add_missing()
    elif args.status:
        status()
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
