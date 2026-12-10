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
from kaggle_accounts import (load_accounts, run as kaggle_run, token_owner,
                             kernel_version)  # noqa: E402
from experiment_specs import DEFAULT_EXP, EXPERIMENTS, CONTROLS  # noqa: E402
from experiment_report import summarize, build_report, algo_info, baseline_free  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
EXP_ROOT = ROOT / "experiments"
STATE_PATH = EXP_ROOT / "state.json"
ANALYSIS_QUEUE = EXP_ROOT / "analysis_queue.json"
LOG_PATH = EXP_ROOT / "runner.log"
REPORT_PATH = ROOT / "reports" / "experiments.md"
LOCK_PATH = EXP_ROOT / "runner.lock"
NOTEBOOK = {"mappo": ROOT / "notebooks" / "A_policy_based.ipynb",
            "vdn": ROOT / "notebooks" / "A_value_based.ipynb"}
DATASET = "kimanh2002/battle-zones"
MODEL = "kimanh2002/base-policy/pytorch/state3/1"
MAX_ACTIVE = 2
POLL_SECONDS = 60
EXCLUDED_ACCOUNTS = {"ducnehehe"} | {  # no GPU / no internet in kernels
    name.strip().lower()
    for name in os.environ.get("KAGGLE_EXCLUDE_ACCOUNTS", "").split(",")
    if name.strip()
}


def log(msg):
    EXP_ROOT.mkdir(parents=True, exist_ok=True)
    line = f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {msg}"
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line, flush=True)


def slug(algo, tag, exp=None):
    """Kernel slug: {family}-{algo}-{config}, e.g. policy-mappo-mix70."""
    family, alg = algo_info(algo, exp)
    fam = family.split("-")[0]
    parts = [p for p in str(tag).lower().replace("_", "-").split("-")
             if p and p not in ("mappo", "vdn", alg.lower())]
    config = "-".join(parts) or "run"
    return f"{fam}-{alg.lower()}-{config}"[:50]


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


def write_metadata(algo, tag, account, code_file, out_dir, exp=None):
    name = slug(algo, tag, exp)
    meta = {
        "id": f"{account}/{name}",
        "title": name,
        "code_file": code_file,
        "language": "python",
        "kernel_type": "notebook",
        "is_private": True,
        "enable_gpu": True,
        "enable_tpu": False,
        "enable_internet": True,
        "machine_shape": "",
        "dataset_sources": [DATASET] + list((exp or {}).get("EXTRA_DATASETS", [])),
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


def working_accounts(allow_zero_quota=False):
    out = []
    for acc in load_accounts():
        if acc[0].lower() in EXCLUDED_ACCOUNTS:
            log(f"account {acc[0]}: excluded")
            continue
        owner = token_owner(acc)
        if owner and owner.lower() != acc[0].lower():
            log(f"account {acc[0]}: token belongs to {owner} -> SKIPPED")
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
            remaining = None
            for line in ((r.stdout or "") + (r.stderr or "")).splitlines():
                parts = line.split()
                if len(parts) >= 3 and parts[0].upper() == "GPU":
                    try:
                        remaining = float(parts[2].rstrip("hH"))
                    except ValueError:
                        remaining = None
                    break
            if remaining is not None and remaining <= 0.05:
                if allow_zero_quota:
                    out.append(acc)
                    log(f"account {acc[0]}: no GPU quota left (polling only)")
                    continue
                log(f"account {acc[0]}: no GPU quota left -> SKIPPED")
                continue
            out.append(acc)
            log(f"account {acc[0]}: available" + (f" ({remaining:.2f}h left)" if remaining is not None else ""))
        elif owner is None:
            # Unknown identity and no working quota call: almost always a broken token.
            log(f"account {acc[0]}: unknown owner + quota failed -> SKIPPED")
        else:
            # Quota checks are dynamically rate-limited; keep a verified account.
            out.append(acc)
            log(f"account {acc[0]}: quota check unavailable, using anyway")
    return out


def push(entry, tag, account):
    short = entry.get("tag", tag)
    write_metadata(entry["algo"], short, account[0], entry["code_file"], entry["dir"],
                   entry.get("exp"))
    try:
        r = kaggle_run(account, ["kernels", "push", "-p", entry["dir"]], timeout=900)
    except Exception as e:  # noqa: BLE001
        entry.update(status="error", error=f"push {type(e).__name__}")
        return False
    text = (r.stdout or "") + (r.stderr or "")
    if r.returncode == 0 and "successfully pushed" in text.lower():
        m = re.search(r"https://www\.kaggle\.com/code/([^/\s]+)/([^/\s]+)", text)
        kid = (f"{m.group(1)}/{m.group(2)}" if m
               else f"{account[0]}/{slug(entry['algo'], short, entry.get('exp'))}")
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
    # Transient DNS/SSL/auth failures carry "ERROR" in their text; never treat them as
    # a kernel failure or the entry is lost while the kernel is still running.
    if any(k in text for k in ("NAMERESOLUTIONERROR", "INTROSPECTTOKEN", "SSLERROR",
                               "MAX RETRIES EXCEEDED", "CONNECTIONERROR", "TIMED OUT")):
        return "running", ""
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
    entry["kernel_version"] = kernel_version(account, entry["kernel_id"])
    entry["downloaded_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
    entry["status"] = "complete"
    entry["error"] = None
    log(f"downloaded {entry['kernel_id']} best_S_B={entry['summary'].get('best_sb')}")
    return True


def _exp_sig(exp):
    return tuple(sorted((k, (exp or {}).get(k, DEFAULT_EXP[k])) for k in DEFAULT_EXP))


def add_proposals(state, parent_tag, algo, proposals):
    """Queue follow-up experiments proposed by the analysis (deduplicated per algo)."""
    existing = {(e.get("algo"), _exp_sig(e.get("exp")))
                for e in state["experiments"].values()}
    added = []
    for p in proposals or []:
        exp = dict(DEFAULT_EXP)
        exp.update(p.get("overrides") or {})
        sig = _exp_sig(exp)
        if (algo, sig) in existing:
            continue
        tag = str(p.get("tag") or "auto")[:40]
        key = f"{algo}_{tag}"
        if key in state["experiments"]:
            continue
        d = EXP_ROOT / key
        try:
            code = build_notebook(algo, exp, d)
        except Exception as e:  # noqa: BLE001
            log(f"proposal build failed {key}: {type(e).__name__}")
            continue
        state["experiments"][key] = {
            "algo": algo, "tag": tag, "desc": p.get("desc", "auto proposal"),
            "exp": exp, "dir": str(d), "code_file": code, "status": "pending",
            "account": None, "kernel_id": None, "pushed_at": None,
            "result": None, "summary": None, "error": None, "download_tries": 0,
            "retry_at": 0, "proposed_by": parent_tag,
        }
        existing.add((algo, sig))
        added.append(key)
        log(f"proposed {key} from {parent_tag} exp={json.dumps(exp)}")
    return added


def load_analysis_queue():
    if ANALYSIS_QUEUE.is_file():
        try:
            return json.loads(ANALYSIS_QUEUE.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            return []
    return []


def save_analysis_queue(queue):
    EXP_ROOT.mkdir(parents=True, exist_ok=True)
    ANALYSIS_QUEUE.write_text(json.dumps(queue, indent=2), encoding="utf-8")


def queue_analysis(tag, entry):
    """Flag a finished result for Claude's deep analysis (no rule-based analysis)."""
    queue = load_analysis_queue()
    if any(item.get("tag") == tag for item in queue):
        return
    queue.append({"tag": tag, "algo": entry.get("algo"),
                  "queued_at": time.strftime("%Y-%m-%d %H:%M:%S")})
    save_analysis_queue(queue)


def _post_download(state, tag, entry):
    # Mode for routing straight to the interactive Claude session: stop the runner on
    # download so Claude Code notifies the session, which then analyses with full context.
    if os.environ.get("RUNNER_EXIT_ON_DOWNLOAD", "0") == "1":
        entry["needs_analysis"] = True
        entry["analysis_queued_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
        queue_analysis(tag, entry)
        save_state(state)
        report(state)
        log(f"exit-on-download: {tag} (session should analyse and restart)")
        raise SystemExit(0)
    # Event-driven: Claude runs ONLY when a result is downloaded (no idle schedule).
    if os.environ.get("CLAUDE_ANALYST", "1") == "1":
        try:
            from claude_analyst import analyze_result
            text, proposals = analyze_result(tag, entry, state)
            entry["analysis_text"] = text
            entry["analysis_done_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
            entry["needs_analysis"] = False
            entry["proposals_added"] = add_proposals(state, tag, entry["algo"], proposals)
            save_analysis_queue([x for x in load_analysis_queue() if x.get("tag") != tag])
            log(f"claude analysis done: {tag}; new proposals={len(entry['proposals_added'])}")
            return
        except Exception as e:  # noqa: BLE001
            log(f"claude analysis failed {tag}: {type(e).__name__}; queueing for later")
    entry["needs_analysis"] = True
    entry["analysis_queued_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
    queue_analysis(tag, entry)
    log(f"queued for Claude analysis: {tag}")


def controls():
    out = []
    for tag, algo, rel, desc in CONTROLS:
        p = ROOT / rel
        if p.is_file():
            res = json.loads(p.read_text(encoding="utf-8"))
            out.append((tag, algo, desc, res.get("experiment_config"), summarize(res)))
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
    push_enabled = bool(accounts)
    if not accounts:
        accounts = working_accounts(allow_zero_quota=True)
        push_enabled = False
        log("no GPU quota on any account: polling-only mode (no new pushes)")
    if not accounts:
        raise SystemExit("no working accounts")
    by_user = {u: (u, k) for u, k in accounts}
    state["accounts"] = [[u, ""] for u, _ in accounts]
    active = {u: 0 for u, _ in accounts}
    for e in state["experiments"].values():
        if e["status"] in ("running", "queued") and e["account"] in active:
            active[e["account"]] += 1

    while True:
        for tag, e in list(state["experiments"].items()):
            if not push_enabled:
                break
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

        for tag, e in list(state["experiments"].items()):
            if e["status"] not in ("running", "queued"):
                continue
            acc = by_user.get(e["account"])
            if acc is None:
                continue
            st, info = poll_status(e, acc)
            if st == "complete":
                if download(e, acc):
                    _post_download(state, tag, e)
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
        if not baseline_free(exp):
            log(f"skip {key}: baseline in training is evaluation-only")
            continue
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


def queue_completed():
    state = load_state()
    if state is None:
        raise SystemExit("no state")
    n = 0
    for tag, e in state["experiments"].items():
        if (e.get("status") == "complete" and e.get("summary")
                and not e.get("analysis_text") and not e.get("analysis")
                and not e.get("needs_analysis")):
            e["needs_analysis"] = True
            queue_analysis(tag, e)
            n += 1
    save_state(state)
    report(state)
    log(f"queued {n} completed results for Claude analysis")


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
    ap.add_argument("--analyze", action="store_true", help="queue completed results for Claude")
    ap.add_argument("--queue-analysis", action="store_true", help="same as --analyze")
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
    elif args.analyze or args.queue_analysis:
        queue_completed()
    elif args.add_missing:
        add_missing()
    elif args.status:
        status()
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
