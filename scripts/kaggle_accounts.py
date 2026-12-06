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
EXCLUDED = {"ducnehehe"} | {  # no GPU/internet in kernels
    name.strip().lower()
    for name in os.environ.get("KAGGLE_EXCLUDE_ACCOUNTS", "").split(",")
    if name.strip()
}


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


def token_owner(account, timeout=180):
    """Best-effort real owner of a token.

    `datasets list -m` only lists datasets owned by the authenticated account, so the
    ref prefix is the token's real username. Returns None when the account owns nothing
    (identity cannot be inferred this way).
    """
    try:
        r = run(account, ["datasets", "list", "-m", "--page-size", "50"], timeout=timeout)
    except Exception:  # noqa: BLE001
        return None
    text = (r.stdout or "") + (r.stderr or "")
    counts = {}
    for line in text.splitlines():
        line = line.strip()
        if "/" not in line or line.lower().startswith("ref"):
            continue
        owner = line.split()[0].split("/")[0].strip()
        if owner and owner.lower() not in ("warning:", "error:"):
            counts[owner] = counts.get(owner, 0) + 1
    return max(counts, key=counts.get) if counts else None


def kernel_version(account, ref, timeout=120):
    """Current Kaggle notebook version number for `owner/slug` (best effort)."""
    user, key = account
    owner, slug = ref.split("/", 1)
    old = {k: os.environ.get(k) for k in ("KAGGLE_CONFIG_DIR", "KAGGLE_API_TOKEN")}
    os.environ["KAGGLE_CONFIG_DIR"] = config_dir(user, key)
    os.environ["KAGGLE_API_TOKEN"] = key
    try:
        from kaggle.api.kaggle_api_extended import KaggleApi
        from kagglesdk.kernels.types.kernels_api_service import ApiGetKernelRequest

        api = KaggleApi()
        api.authenticate()
        with api.build_kaggle_client() as client:
            req = ApiGetKernelRequest()
            req.user_name = owner
            req.kernel_slug = slug
            resp = client.kernels.kernels_api_client.get_kernel(req)
        version = int(getattr(resp.metadata, "current_version_number", 0) or 0)
        return version or None
    except Exception:  # noqa: BLE001
        return None
    finally:
        for k, v in old.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v


def verified_accounts(accounts=None, log=print):
    """Drop accounts whose label does not match the token's real owner.

    A pasted token from another login authenticates as that other user; pushing
    `{label}/{slug}` then fails with 409 Conflict. Checking ownership up front avoids
    wasting session slots and mis-attributing kernels.
    """
    out = []
    for acc in accounts or load_accounts():
        if acc[0].lower() in EXCLUDED:
            log(f"account {acc[0]}: excluded")
            continue
        owner = token_owner(acc)
        if owner is None:
            log(f"account {acc[0]}: owner unknown (no owned datasets); keeping")
            out.append(acc)
        elif owner.lower() != acc[0].lower():
            log(f"account {acc[0]}: token belongs to {owner} -> SKIPPED")
        else:
            log(f"account {acc[0]}: token verified")
            out.append(acc)
    return out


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
