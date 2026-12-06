"""List recent kernels and their session status for every stored Kaggle account."""
import argparse
import datetime
import json
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kaggle_accounts import load_accounts, config_dir, EXCLUDED  # noqa: E402


def parse_time(value):
    try:
        dt = datetime.datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=datetime.timezone.utc)
        return dt
    except Exception:  # noqa: BLE001
        return None


def fetch_one(acc, hours, include_all):
    os.environ["KAGGLE_CONFIG_DIR"] = config_dir(*acc)
    os.environ["KAGGLE_API_TOKEN"] = acc[1]
    from kaggle.api.kaggle_api_extended import KaggleApi

    api = KaggleApi()
    api.authenticate()
    now = datetime.datetime.now(datetime.timezone.utc)
    rows = []
    token = None
    for _ in range(5):
        resp = api.kernels_list_with_response(mine=True, page_size=100, page_token=token)
        for k in getattr(resp, "kernels", []) or []:
            ref = getattr(k, "ref", "") or ""
            last = getattr(k, "last_run_time", None)
            dt = parse_time(last)
            if not include_all and dt is not None and (now - dt).total_seconds() > hours * 3600:
                continue
            try:
                status = str(getattr(api.kernels_status(ref), "status", ""))
            except Exception as e:  # noqa: BLE001
                status = "ERR:" + type(e).__name__
            rows.append({"ref": ref, "last": str(last), "status": status})
        token = getattr(resp, "next_page_token", None)
        if not token:
            break
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=int, default=48)
    ap.add_argument("--all", action="store_true", help="include every kernel, not only recent")
    ap.add_argument("--one")
    args = ap.parse_args()

    accounts = [a for a in load_accounts() if a[0].lower() not in EXCLUDED]
    if args.one:
        acc = next(a for a in accounts if a[0] == args.one)
        print(json.dumps(fetch_one(acc, args.hours, args.all)))
        return

    for acc in accounts:
        user = acc[0]
        env = os.environ.copy()
        env["KAGGLE_CONFIG_DIR"] = config_dir(*acc)
        env["KAGGLE_API_TOKEN"] = acc[1]
        cmd = [sys.executable, __file__, "--one", user, "--hours", str(args.hours)]
        if args.all:
            cmd.append("--all")
        r = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=300)
        print("==", user)
        if r.returncode != 0 or not r.stdout.strip():
            print("   list failed:", (r.stderr or "").strip().splitlines()[-1][:160] if r.stderr else "?")
            continue
        lines = [l for l in r.stdout.splitlines() if l.strip()]
        data_line = next((l for l in reversed(lines) if l.lstrip().startswith("[")), None)
        if data_line is None:
            print("   bad output:", (lines[-1][:160] if lines else "?"))
            continue
        try:
            rows = json.loads(data_line)
        except json.JSONDecodeError:
            print("   bad json"); continue
        rows.sort(key=lambda x: x["last"], reverse=True)
        for row in rows:
            print(f"   {row['status']:14s} {row['last'][:19]:20s} {row['ref']}")
        running = sum("RUNNING" in x["status"] or "QUEUED" in x["status"] for x in rows)
        print(f"   -> {running} running/queued of {len(rows)} recent")


if __name__ == "__main__":
    main()
