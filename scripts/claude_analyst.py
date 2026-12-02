"""Event-driven analyst: call Claude Code (`claude -p`) once per downloaded result.

Invoked by `experiment_runner._post_download`. The prompt carries the experiment config,
metrics, six eval rows and the valid leaderboard; Claude returns markdown + proposals as
strict JSON. No scheduled calls are made when nothing new is downloaded.
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _baseline_free(exp):
    exp = exp or {}
    return (float(exp.get("BASE_MIX_PROB", 0.0) or 0.0) == 0.0
            and not exp.get("INIT_FROM_BASE")
            and float(exp.get("BASE_KL_COEF", 0.0) or 0.0) == 0.0)


def _leaderboard(state, limit=10):
    rows = []
    for tag, e in state.get("experiments", {}).items():
        if e.get("status") != "complete" or not e.get("summary"):
            continue
        exp = e.get("exp") or {}
        if not _baseline_free(exp):
            continue
        sb = e["summary"].get("best_sb")
        if sb is None:
            continue
        rows.append((tag, sb, exp, e["summary"]))
    rows.sort(key=lambda x: -x[1])
    lines = []
    for tag, sb, exp, s in rows[:limit]:
        hb = s.get("hard_base") or {}
        lines.append(f"- {tag}: S_B={sb:.3f}, hard win={100*(hb.get('win') or 0):.0f}%, "
                     f"kill={hb.get('kill_pct', 0):.1f}%, death={hb.get('death_pct', 0):.1f}%, "
                     f"config={json.dumps(exp, sort_keys=True)}")
    return "\n".join(lines) or "(none)"


def _prompt(tag, entry, state):
    exp = entry.get("exp") or {}
    summary = entry.get("summary") or {}
    rows = (entry.get("result") or {}).get("rows") or []
    row_lines = []
    for r in rows:
        m = r.get("metrics") or {}
        row_lines.append(
            f"- {r.get('experiment')} vs {r.get('opponent')}: "
            f"W/D/L={100*(m.get('win') or 0):.0f}/{100*(m.get('draw') or 0):.0f}/{100*(m.get('loss') or 0):.0f}, "
            f"kill={m.get('kill_pct', 0):.1f}%, death={m.get('death_pct', 0):.1f}%, "
            f"len={m.get('mean_len', 0):.0f}")
    return f"""You are analyzing ONE finished Kaggle MARL experiment for a student assignment.
Repository: {ROOT}
Experiment tag: {tag}
Config: {json.dumps(exp, sort_keys=True, ensure_ascii=False)}
Summary: {json.dumps(summary, sort_keys=True, ensure_ascii=False)}
Eval rows:
{chr(10).join(row_lines) or '(no rows)'}

Valid leaderboard (baseline-free training only):
{_leaderboard(state)}

PROTOCOL RULES (mandatory):
- The staff baseline policy is EVALUATION-ONLY. Never propose experiments with
  BASE_MIX_PROB > 0, INIT_FROM_BASE = true, or BASE_KL_COEF > 0.
- Proposals may only use keys from scripts/experiment_specs.py DEFAULT_EXP.
- Do not duplicate a config already on the leaderboard. Max 2 proposals.

Write a deep analysis in Vietnamese: what worked, what did not, likely causes, and
1-3 concrete next experiments. Then return ONLY strict JSON (no markdown fences, no prose):
{{"analysis_markdown": "## ...\\n...", "proposals": [{{"tag": "...", "desc": "...", "overrides": {{...}}}}]}}
"""


def analyze_result(tag, entry, state, timeout=900):
    """Return (markdown, proposals). Raises on CLI/parse failure."""
    exe = shutil.which("claude") or "claude"
    proc = subprocess.run([exe, "-p", _prompt(tag, entry, state), "--output-format", "text"],
                          cwd=str(ROOT), capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=timeout)
    out = (proc.stdout or "").strip()
    if proc.returncode != 0 or not out:
        raise RuntimeError(f"claude -p failed rc={proc.returncode}: {(proc.stderr or '')[-300:]}")
    match = re.search(r"\{.*\}", out, re.S)
    if not match:
        raise ValueError("no JSON object in claude output")
    data = json.loads(match.group(0))
    markdown = str(data.get("analysis_markdown") or "").strip()
    proposals = data.get("proposals") or []
    if not markdown:
        raise ValueError("empty analysis_markdown")
    if not isinstance(proposals, list):
        proposals = []
    return markdown, proposals


if __name__ == "__main__":
    # Manual test: python scripts/claude_analyst.py <tag>
    import experiment_runner as R
    st = R.load_state()
    tag = sys.argv[1]
    md, props = analyze_result(tag, st["experiments"][tag], st)
    print(md[:500])
    print(json.dumps(props, ensure_ascii=False, indent=1))
