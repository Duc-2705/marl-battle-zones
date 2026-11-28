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
        return ""
    parts = []
    if (exp.get("EASY_MINUTES"), exp.get("HARD_MINUTES")) != (
            DEFAULT_EXP["EASY_MINUTES"], DEFAULT_EXP["HARD_MINUTES"]):
        parts.append(f"budget={exp.get('EASY_MINUTES'):.0f}/{exp.get('HARD_MINUTES'):.0f}")
    if exp.get("BASE_MIX_PROB") != DEFAULT_EXP["BASE_MIX_PROB"]:
        parts.append(f"mix={exp.get('BASE_MIX_PROB'):.2f}")
    if exp.get("DEAD_PENALTY") != DEFAULT_EXP["DEAD_PENALTY"]:
        parts.append(f"dead={exp.get('DEAD_PENALTY'):.1f}")
    if exp.get("HP_SHAPING") != DEFAULT_EXP["HP_SHAPING"]:
        parts.append(f"hp={exp.get('HP_SHAPING'):.2f}")
    if exp.get("GREEN_SHAPING") != DEFAULT_EXP["GREEN_SHAPING"]:
        parts.append(f"green={exp.get('GREEN_SHAPING'):.2f}")
    if exp.get("INIT_HARD_FROM_EASY") != DEFAULT_EXP["INIT_HARD_FROM_EASY"]:
        parts.append("init=yes")
    if exp.get("INIT_FROM_BASE") != DEFAULT_EXP["INIT_FROM_BASE"]:
        parts.append("baseinit=yes")
    if exp.get("CRITIC_MODE") != DEFAULT_EXP["CRITIC_MODE"]:
        parts.append(f"critic={exp.get('CRITIC_MODE')}")
    if exp.get("VALUE_ALGO") != DEFAULT_EXP["VALUE_ALGO"]:
        parts.append(f"algo={exp.get('VALUE_ALGO')}")
    if exp.get("DETERMINISTIC_EVAL") != DEFAULT_EXP["DETERMINISTIC_EVAL"]:
        parts.append("det=yes")
    return ", ".join(parts) or "control"


def _row_line(tag, algo, desc, exp, summary, status="complete"):
    if summary and summary.get("best_sb") is not None:
        pol = summary["best_policy"]
        m = summary["hard_base"] if pol == "hard" else summary["easy_base"]
        sbv = summary["best_sb"]
        wdl = f"{100*m['win']:.0f}/{100*m['draw']:.0f}/{100*m['loss']:.0f}"
        kd = f"{m['kill_pct']:.1f}/{m['death_pct']:.1f}"
        hr = summary.get("hard_random")
        hrw = f"{100*hr['win']:.0f}% / kill {hr['kill_pct']:.1f}%" if hr else "-"
        mins = (summary.get("training_seconds") or 0) / 60.0
        return (f"| {tag} | {algo} | {cfg_str(exp)} | {sbv:.3f} | {pol} | {wdl} | {kd} | "
                f"{hrw} | {mins:.1f} |")
    return f"| {tag} | {algo} | {cfg_str(exp)} | - | - | - | - | - | - |"


def build_report(state, controls, classes, path):
    entries = []
    for tag, e in state.get("experiments", {}).items():
        entries.append((tag, e))
    completed = [(t, e) for t, e in entries if e.get("status") == "complete" and e.get("summary")]
    completed.sort(key=lambda x: x[1]["summary"]["best_sb"], reverse=True)

    lines = [
        "# Kaggle experiments — batch 1",
        "",
        f"Generated {datetime.datetime.now().isoformat(timespec='minutes')}  ",
        f"Accounts: {', '.join(a[0] for a in state.get('accounts', [])) or 'pending'}  ",
        "Metric: `S_B` computed on the staff base policy (proxy for Subtask B).",
        "",
        "## Ranking (completed)",
        "",
        "| # | tag | algo | config | best S_B | policy | W/D/L | kill/death | hard random | train min |",
        "|---:|---|---|---|---:|---|---|---|---|---:|",
    ]
    for i, (tag, e) in enumerate(completed, 1):
        lines.append(f"| {i} " + _row_line(tag, e.get("algo"), e.get("desc"),
                                             e.get("exp"), e.get("summary")))

    if controls:
        lines += ["", "## Controls (previous run)", "",
                  "| tag | algo | config | best S_B | policy | W/D/L | kill/death | hard random | train min |",
                  "|---|---|---|---:|---|---|---|---|---:|"]
        for tag, algo, desc, exp, summary in controls:
            lines.append(_row_line(tag, algo, desc, exp, summary))

    pending = [(t, e) for t, e in entries if e.get("status") != "complete"]
    if pending:
        lines += ["", "## Pending / failed", "",
                  "| tag | algo | status | account | error |", "|---|---|---|---|---|"]
        for tag, e in pending:
            err = (e.get("error") or "")[:160].replace("|", "/")
            lines.append(f"| {tag} | {e.get('algo')} | {e.get('status')} | {e.get('account') or '-'} | {err} |")

    lines += ["", "## Details", ""]
    for tag, e in completed:
        s = e["summary"]
        exp = e.get("exp") or {}
        lines += [f"### {tag} — {e.get('desc', '')}", "",
                  f"config: `{json.dumps(exp)}`  ",
                  f"training: {(s.get('training_seconds') or 0)/60:.1f} min  ",
                  f"S_B(hard policy) = {s['sb_hard']:.4f} · S_B(easy→hard policy) = {s['sb_easy']:.4f}",
                  "",
                  "| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |",
                  "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
        rows = [(e2.get("experiment"), e2.get("opponent"), e2.get("episodes"), e2.get("metrics"))
                for e2 in e.get("result", {}).get("rows", [])]
        for name, opp, eps, m in rows:
            if not m:
                lines.append(f"| {name} | {opp} | {eps} | pending | | | | | | |")
                continue
            lines.append(f"| {name} | {opp} | {eps} | {100*m['win']:.0f} | {100*m['draw']:.0f} | "
                         f"{100*m['loss']:.0f} | {m['kill_pct']:.2f} | {m['death_pct']:.2f} | "
                         f"{m['kd_ratio']:.2f} | {m['mean_len']:.0f} |")
        lines.append("")

    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")
