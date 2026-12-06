"""Summaries and markdown report for the Kaggle experiment batch."""
import datetime
import json
from pathlib import Path

from experiment_specs import DEFAULT_EXP


def sb(W, D, k, d):
    return 0.8 * (W + 0.5 * D) + 0.2 * (k - d + 100.0) / 200.0


def summarize(results):
    rows = {(r.get("experiment"), r.get("opponent")): r.get("metrics")
            for r in results.get("rows", []) if r.get("metrics")}
    get = rows.get

    def score(m):
        return sb(m["win"], m["draw"], m["kill_pct"], m["death_pct"])

    hard_base = get(("hard_to_hard", "base_policy"))
    easy_base = get(("easy_to_hard", "base_policy"))
    hard_rand = get(("hard_to_hard", "random"))
    easy_rand = get(("easy_to_easy", "random"))
    transfer_rand = get(("easy_to_hard", "random"))

    candidates = []
    if hard_base:
        candidates.append(("hard", score(hard_base), hard_base))
    if easy_base:
        candidates.append(("easy", score(easy_base), easy_base))
    best = max(candidates, key=lambda x: x[1]) if candidates else None

    return {
        "training_seconds": results.get("training_seconds"),
        "hard_base": hard_base,
        "easy_base": easy_base,
        "hard_random": hard_rand,
        "easy_random": easy_rand,
        "transfer_random": transfer_rand,
        "sb_hard": score(hard_base) if hard_base else None,
        "sb_easy": score(easy_base) if easy_base else None,
        "best_policy": best[0] if best else None,
        "best_sb": best[1] if best else None,
    }


def cfg_str(exp):
    if not exp:
        return "unrecorded"

    def val(key):
        return exp.get(key, DEFAULT_EXP[key])

    parts = []
    if (val("EASY_MINUTES"), val("HARD_MINUTES")) != (
            DEFAULT_EXP["EASY_MINUTES"], DEFAULT_EXP["HARD_MINUTES"]):
        parts.append(f"budget={val('EASY_MINUTES'):.0f}/{val('HARD_MINUTES'):.0f}")
    if val("BASE_MIX_PROB") != DEFAULT_EXP["BASE_MIX_PROB"]:
        parts.append(f"mix={val('BASE_MIX_PROB'):.2f}")
    if val("DEAD_PENALTY") != DEFAULT_EXP["DEAD_PENALTY"]:
        parts.append(f"dead={val('DEAD_PENALTY'):.1f}")
    if val("STEP_REWARD") != DEFAULT_EXP["STEP_REWARD"]:
        parts.append(f"step={val('STEP_REWARD'):.3f}")
    if val("REWARD_SCALE") != DEFAULT_EXP["REWARD_SCALE"]:
        parts.append(f"scale={val('REWARD_SCALE'):.0f}")
    if val("DOUBLE_Q") != DEFAULT_EXP["DOUBLE_Q"]:
        parts.append("dq")
    if val("VDN_LR") != DEFAULT_EXP["VDN_LR"]:
        parts.append(f"lr={val('VDN_LR'):.1e}")
    if (val("VDN_BATCH"), val("VDN_TRAIN_EVERY")) != (
            DEFAULT_EXP["VDN_BATCH"], DEFAULT_EXP["VDN_TRAIN_EVERY"]):
        parts.append(f"bs={val('VDN_BATCH')}/{val('VDN_TRAIN_EVERY')}")
    if val("HP_SHAPING") != DEFAULT_EXP["HP_SHAPING"]:
        parts.append(f"hp={val('HP_SHAPING'):.2f}")
    if val("GREEN_SHAPING") != DEFAULT_EXP["GREEN_SHAPING"]:
        parts.append(f"green={val('GREEN_SHAPING'):.2f}")
    if val("ENEMY_HP_SHAPING") != DEFAULT_EXP["ENEMY_HP_SHAPING"]:
        parts.append(f"ehp={val('ENEMY_HP_SHAPING'):.2f}")
    if val("ADV_SHAPING") != DEFAULT_EXP["ADV_SHAPING"]:
        parts.append(f"adv={val('ADV_SHAPING'):.2f}")
    if val("FOCUS_SHAPING") != DEFAULT_EXP["FOCUS_SHAPING"]:
        parts.append(f"focus={val('FOCUS_SHAPING'):.2f}")
    if val("ATTACK_PENALTY") != DEFAULT_EXP["ATTACK_PENALTY"]:
        parts.append(f"attack={val('ATTACK_PENALTY'):.2f}")
    if val("ACTION_MASK") != DEFAULT_EXP["ACTION_MASK"]:
        parts.append("mask")
    if val("ATK_REWARD") != DEFAULT_EXP["ATK_REWARD"]:
        parts.append(f"atk={val('ATK_REWARD'):.2f}")
    if val("APPROACH_COEF") != DEFAULT_EXP["APPROACH_COEF"]:
        parts.append(f"appr={val('APPROACH_COEF'):.2f}")
    if val("BASE_KL_COEF") != DEFAULT_EXP["BASE_KL_COEF"]:
        parts.append(f"kl={val('BASE_KL_COEF'):.2f}")
    if (val("QTRAN_OPT_WEIGHT") != DEFAULT_EXP["QTRAN_OPT_WEIGHT"]
            or val("QTRAN_NOPT_WEIGHT") != DEFAULT_EXP["QTRAN_NOPT_WEIGHT"]):
        parts.append(f"qaux={val('QTRAN_OPT_WEIGHT'):.1f}/{val('QTRAN_NOPT_WEIGHT'):.1f}")
    if val("INIT_HARD_FROM_EASY") != DEFAULT_EXP["INIT_HARD_FROM_EASY"]:
        parts.append("init=yes")
    if val("INIT_FROM_BASE") != DEFAULT_EXP["INIT_FROM_BASE"]:
        parts.append("baseinit=yes")
    if val("OPPONENT_MODE") != DEFAULT_EXP["OPPONENT_MODE"]:
        parts.append(f"opp={val('OPPONENT_MODE')}")
    if val("VALUE_ALGO") == "maddpg":
        parts.append("maddpg")
    if val("DETERMINISTIC_EVAL") != DEFAULT_EXP["DETERMINISTIC_EVAL"]:
        parts.append("det=yes")
    return ", ".join(parts) or "control"


def _kernel_ref(entry):
    ref = entry.get("kernel_id")
    if not ref:
        return "-"
    owner, _, slug = ref.partition("/")
    return f"{owner.lower()}/{slug}" if slug else ref


def _version(entry):
    v = entry.get("kernel_version")
    return f"v{v}" if v else "-"


def algo_info(algo, exp):
    """(family, concrete algorithm) from the notebook family + EXP knobs."""
    exp = exp or {}
    if algo == "mappo":
        mode = exp.get("CRITIC_MODE", "global")
        return "policy-based", {"local": "IPPO", "coma": "COMA"}.get(mode, "MAPPO")
    value = exp.get("VALUE_ALGO", "vdn")
    if value == "maddpg":
        # MADDPG is an actor-critic method even though it runs in the value notebook.
        return "policy-based", "MADDPG"
    return "value-based", {"qmix": "QMIX", "qplex": "QPLEX", "qtran": "QTRAN"}.get(value, "VDN")


def baseline_free(exp):
    """True when training never used the staff baseline (opponent/init/KL)."""
    exp = exp or {}
    return (float(exp.get("BASE_MIX_PROB", 0.0) or 0.0) == 0.0
            and not exp.get("INIT_FROM_BASE")
            and float(exp.get("BASE_KL_COEF", 0.0) or 0.0) == 0.0)


def _sep(n, right=()):
    return "|" + "|".join("---:" if i in right else "---" for i in range(n)) + "|"


def display_tag(tag, algo, exp):
    """Consistent tag: {algo}_{config}, stripping the notebook-family prefix."""
    _, alg = algo_info(algo, exp)
    a = alg.lower()
    parts = [p for p in str(tag).lower().replace("-", "_").split("_")
             if p and p not in ("mappo", "vdn", a)]
    cfg = "_".join(parts)
    return f"{a}_{cfg}" if cfg else a


def _pulled(entry):
    ts = entry.get("downloaded_at")
    if not ts:
        return "-"
    try:
        dt = datetime.datetime.fromisoformat(ts)
    except ValueError:
        return ts
    return dt.strftime("%H:%M %d/%m/%y")


def _row_line(tag, algo, desc, exp, summary, account="-", kernel="-", version=None,
              pulled="-", planned_exp=None, opponent=None):
    ver = f"v{version}" if version else "-"
    kref = f"`{kernel}`" if kernel and kernel != "-" else "-"
    family, alg = algo_info(algo, exp or planned_exp)
    opp = (exp or {}).get("OPPONENT_MODE") or opponent or "unrecorded"
    dtag = display_tag(tag, algo, exp or planned_exp)
    if summary and summary.get("best_sb") is not None:
        pol = summary["best_policy"]
        m = summary["hard_base"] if pol == "hard" else summary["easy_base"]
        sbv = summary["best_sb"]
        wdl = f"{100*m['win']:.0f}/{100*m['draw']:.0f}/{100*m['loss']:.0f}"
        kd = f"{m['kill_pct']:.1f}/{m['death_pct']:.1f}"
        hr = summary.get("hard_random")
        hrw = f"{100*hr['win']:.0f}% / kill {hr['kill_pct']:.1f}%" if hr else "-"
        mins = (summary.get("training_seconds") or 0) / 60.0
        return (f"| {dtag} | {family} | {alg} | {opp} | {account} | {kref} | {ver} | {pulled} | {cfg_str(exp)} | "
                f"{sbv:.3f} | {pol} | {wdl} | {kd} | {hrw} | {mins:.1f} |")
    return (f"| {dtag} | {family} | {alg} | {opp} | {account} | {kref} | {ver} | {pulled} | {cfg_str(exp)} | "
            f"- | - | - | - | - | - |")


def build_report(state, controls, classes, path):
    entries = []
    for tag, e in state.get("experiments", {}).items():
        entries.append((tag, e))
    completed = []
    invalid = []
    for tag, entry in entries:
        if entry.get("status") == "complete" and entry.get("summary"):
            exp = ((entry.get("result") or {}).get("experiment_config")
                   or entry.get("exp"))
            group = completed if baseline_free(exp) else invalid
            group.append((tag, entry, exp))
    completed.sort(key=lambda x: (x[1]["summary"]["best_sb"] is not None,
                                  x[1]["summary"]["best_sb"] or 0), reverse=True)

    lines = [
        "# Kaggle experiments — batch 1",
        "",
        f"Generated {datetime.datetime.now().isoformat(timespec='minutes')}  ",
        f"Accounts: {', '.join(a[0] for a in state.get('accounts', [])) or 'pending'}  ",
        "Metric: `S_B` computed on the staff base policy (proxy for Subtask B).",
        "Completed-run configuration comes from the downloaded results where recorded.",
        "",
        "## Ranking (completed)",
        "",
        "| # | tag | family | algo | opp | account | kernel | ver | pulled | config | best S_B | policy | W/D/L | kill/death | hard random | train min |",
        _sep(16, {0, 10}),
    ]
    for i, (tag, e, exp) in enumerate(completed, 1):
        lines.append(f"| {i} " + _row_line(tag, e.get("algo"), e.get("desc"),
                                             exp, e.get("summary"),
                                             account=e.get("account") or "-",
                                             kernel=_kernel_ref(e),
                                             version=e.get("kernel_version"),
                                             pulled=_pulled(e),
                                             planned_exp=e.get("exp"),
                                             opponent=(e.get("result") or {}).get("training_opponent_mode")))

    if invalid:
        lines += ["", f"_{len(invalid)} experiment dùng baseline trong training "
                      "(opponent/init/KL) nên **protocol-invalid** theo rule mới; "
                      "không xếp hạng và không dùng cho submission._"]

    if controls:
        lines += ["", "## Controls (previous run — protocol-invalid: mixed opponent)", "",
                  "| tag | family | algo | opp | account | kernel | ver | pulled | config | best S_B | policy | W/D/L | kill/death | hard random | train min |",
                  _sep(15, {9})]
        for tag, algo, desc, exp, summary in controls:
            lines.append(_row_line(tag, algo, desc, exp, summary))

    pending = [(t, e) for t, e in entries
               if e.get("status") not in ("complete", "skipped")]
    if pending:
        lines += ["", "## Pending / running / failed", "",
                  "| tag | family | algo | opp | account | kernel | ver | status | source | error |",
                  _sep(10)]
        for tag, e in pending:
            err = " ".join((e.get("error") or "").split())[:160].replace("|", "/")
            family, alg = algo_info(e.get("algo"), e.get("exp"))
            dtag = display_tag(tag, e.get("algo"), e.get("exp"))
            opp = (e.get("exp") or {}).get("OPPONENT_MODE", "random")
            lines.append(f"| {dtag} | {family} | {alg} | {opp} | {e.get('account') or '-'} | "
                         f"`{_kernel_ref(e)}` | {_version(e)} | {e.get('status')} | "
                         f"{e.get('proposed_by') or '-'} | {err} |")
    skipped = [(t, e) for t, e in entries if e.get("status") == "skipped"]
    if skipped:
        lines += ["", f"_{len(skipped)} experiment đã loại (skipped): "
                      f"{', '.join(display_tag(t, e.get('algo'), e.get('exp')) for t, e in skipped)}._"]

    lines += ["", "## Details", ""]
    for tag, e, exp in completed:
        s = e["summary"]
        result = e.get("result") or {}
        family, alg = algo_info(e.get("algo"), exp or e.get("exp"))
        dtag = display_tag(tag, e.get("algo"), exp or e.get("exp"))
        config_text = f"`{json.dumps(exp)}`" if exp else "unrecorded"
        protocol = "valid (baseline-free training)" if exp else "unverified (training config unrecorded)"
        opponent = (exp or {}).get("OPPONENT_MODE") or result.get("training_opponent_mode") or "unrecorded"
        score_text = " · ".join(f"S_B({label}) = {s[key]:.4f}"
                                for key, label in (("sb_hard", "hard policy"),
                                                   ("sb_easy", "easy→hard policy"))
                                if s[key] is not None)
        lines += [f"### {dtag} — {e.get('desc', '')}", "",
                  f"family: {family} · algorithm: {alg}  ",
                  f"protocol: {protocol}  ",
                  f"opponent: {opponent}  ",
                  f"account: {e.get('account') or '-'} · kernel: `{_kernel_ref(e)}` · version: {_version(e)}  ",
                  f"pulled: {_pulled(e)}  ",
                  f"config: {config_text}  ",
                  f"training: {(s.get('training_seconds') or 0)/60:.1f} min  ",
                  score_text or "Staff evaluation unavailable.",
                  "",
                  "| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |",
                  "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
        rows = [(e2.get("experiment"), e2.get("opponent"), e2.get("episodes"), e2.get("metrics"))
                for e2 in result.get("rows", [])]
        for name, opp, eps, m in rows:
            if not m:
                lines.append(f"| {name} | {opp} | {eps} | pending | | | | | | |")
                continue
            lines.append(f"| {name} | {opp} | {eps} | {100*m['win']:.0f} | {100*m['draw']:.0f} | "
                         f"{100*m['loss']:.0f} | {m['kill_pct']:.2f} | {m['death_pct']:.2f} | "
                         f"{m['kd_ratio']:.2f} | {m['mean_len']:.0f} |")
        txt = e.get("analysis_text")
        a = e.get("analysis")
        if txt:
            lines.append("")
            lines.extend(txt.strip().splitlines())
        elif a:
            lines.append("")
            lines.append("**Phân tích**")
            for x in a.get("strengths", []):
                lines.append(f"- Tốt: {x}")
            for x in a.get("weaknesses", []):
                lines.append(f"- Chưa tốt: {x}")
            if a.get("causes"):
                lines.append("**Nguyên nhân:** " + " ".join(a["causes"]))
            if a.get("proposals"):
                lines.append("**Đề xuất:** " + "; ".join(
                    f"`{p['tag']}` — {p['desc']}" for p in a["proposals"]))
            added = e.get("proposals_added") or []
            if added:
                lines.append("**Đã thêm vào pending:** " + ", ".join(f"`{t}`" for t in added))
        elif e.get("needs_analysis"):
            lines.append("")
            lines.append("*Chờ Claude phân tích (analysis queue).*")
        lines.append("")

    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")
