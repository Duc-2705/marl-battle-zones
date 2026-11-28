"""Multi-account Kaggle CLI helper.

Reads `~/.kaggle/accounts.txt` (lines: `<username> <api_key> [# note]`) and runs the
Kaggle CLI with a temporary per-account config dir. Keys are never printed.
"""
import json
import os
import subprocess
import sys
import tempfile

ACCOUNTS_FILE = os.path.expanduser("~/.kaggle/accounts.txt")
_ROOT = os.path.join(tempfile.gettempdir(), "kaggle_accts")
EXCLUDED = {"ducnehehe"}  # no GPU/internet in kernels


def load_accounts():
    accounts = []
    if not os.path.isfile(ACCOUNTS_FILE):
        return accounts
    for line in open(ACCOUNTS_FILE, encoding="utf-8", errors="replace"):
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        parts = line.split()
        if len(parts) < 2:
            continue
        user, key = parts[0], parts[1]
        if user and len(key) >= 20 and " " not in user:
            accounts.append((user, key))
    return accounts


def config_dir(user, key):
    d = os.path.join(_ROOT, user)
    os.makedirs(d, exist_ok=True)
    for stale in ("kaggle.json",):  # legacy file would take precedence over the token
        p0 = os.path.join(d, stale)
        if os.path.isfile(p0):
            os.remove(p0)
    p = os.path.join(d, "access_token")
    with open(p, "w", encoding="utf-8") as f:
        f.write(key)
    try:
        os.chmod(p, 0o600)
    except OSError:
        pass
    return d


def run(account, args, timeout=180):
    user, key = account
    env = os.environ.copy()
    env["KAGGLE_CONFIG_DIR"] = config_dir(user, key)
    env["KAGGLE_API_TOKEN"] = key
    env.pop("KAGGLE_USERNAME", None)
    env.pop("KAGGLE_KEY", None)
    return subprocess.run(["kaggle"] + args, env=env, capture_output=True, text=True,
                          timeout=timeout)


def main():
    accounts = load_accounts()
    print("accounts:", len(accounts))
    for acc in accounts:
        user = acc[0]
        try:
            r = run(acc, ["quota"])
        except Exception as e:  # noqa: BLE001
            print("==", user, "ERROR", type(e).__name__)
            continue
        if r.returncode == 0:
            print("==", user)
            for line in r.stdout.strip().splitlines():
                print("  ", line)
        else:
            tail = (r.stderr or "").strip().splitlines()
            print("==", user, "FAIL", tail[-1][:160] if tail else "unknown error")


if __name__ == "__main__":
    main()
