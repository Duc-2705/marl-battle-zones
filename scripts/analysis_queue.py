"""Claude-in-the-loop analysis queue.

The runner never runs rule-based analysis anymore. When a result is downloaded it is
appended to `experiments/analysis_queue.json`; Claude reads the queue, writes a deep
analysis, marks it done, and can apply proposed experiments to the pending list.

Usage:
  python scripts/analysis_queue.py list                 # JSON with config + metrics
  python scripts/analysis_queue.py done TAG --text-file report.md
  python scripts/analysis_queue.py apply TAG --file proposals.json
  python scripts/analysis_queue.py queue-all            # backfill: queue old results
"""
import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import experiment_runner as R  # noqa: E402


def _state():
    state = R.load_state()
    if state is None:
        raise SystemExit("no state")
    return state


def cmd_list(_args):
    queue = R.load_analysis_queue()
    state = _state()
    out = []
    for item in queue:
        e = state["experiments"].get(item["tag"])
        if not e:
            continue
        out.append({
            "tag": item["tag"],
            "algo": e.get("algo"),
            "desc": e.get("desc"),
            "queued_at": item.get("queued_at"),
            "config": e.get("exp"),
            "summary": e.get("summary"),
            "rows": (e.get("result") or {}).get("rows"),
            "training_seconds": (e.get("result") or {}).get("training_seconds"),
        })
    print(json.dumps(out, ensure_ascii=False, indent=1))


def cmd_done(args):
    queue = [item for item in R.load_analysis_queue() if item.get("tag") != args.tag]
    R.save_analysis_queue(queue)
    state = _state()
    entry = state["experiments"].get(args.tag)
    if entry is not None:
        entry["needs_analysis"] = False
        entry["analysis_done_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
        if args.text_file:
            entry["analysis_text"] = Path(args.text_file).read_text(encoding="utf-8")
        R.save_state(state)
        R.report(state)
    print(f"done {args.tag}; queue={len(queue)}")


def cmd_apply(args):
    state = _state()
    entry = state["experiments"].get(args.tag)
    if entry is None:
        raise SystemExit(f"unknown experiment {args.tag}")
    proposals = json.loads(Path(args.file).read_text(encoding="utf-8"))
    added = R.add_proposals(state, args.tag, entry.get("algo"), proposals)
    R.save_state(state)
    R.report(state)
    print("added:", ", ".join(added) if added else "(none; all deduplicated)")


def cmd_queue_all(_args):
    R.queue_completed()


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    p = sub.add_parser("done")
    p.add_argument("tag")
    p.add_argument("--text-file")
    p = sub.add_parser("apply")
    p.add_argument("tag")
    p.add_argument("--file", required=True)
    sub.add_parser("queue-all")
    args = ap.parse_args()
    {"list": cmd_list, "done": cmd_done, "apply": cmd_apply,
     "queue-all": cmd_queue_all}[args.cmd](args)


if __name__ == "__main__":
    main()
