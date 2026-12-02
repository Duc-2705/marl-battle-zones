"""Rule-based analysis of a finished experiment and follow-up proposals.

The runner calls `analyze()` after downloading a result. The returned dict is stored in
`state.json` and rendered by `experiment_report.py`. Proposals are full experiment
overrides (relative to DEFAULT_EXP) that the runner queues as new pending runs.
"""
from experiment_specs import DEFAULT_EXP


def _metrics(summary, key):
    return summary.get(key) or {}


def _pct(x):
    return 100.0 * (x or 0.0)


def _signature(exp):
    return tuple(sorted((k, exp.get(k, DEFAULT_EXP[k])) for k in DEFAULT_EXP))


def _tag_for(exp):
    parts = []
    mix = exp.get("BASE_MIX_PROB", 0.5)
    if abs(mix - 0.5) > 1e-9:
        parts.append(f"m{int(round(mix * 100))}")
    if exp.get("INIT_FROM_BASE"):
        parts.append("bi")
    if exp.get("INIT_HARD_FROM_EASY"):
        parts.append("hi")
    if exp.get("CRITIC_MODE") != "global":
        parts.append(str(exp["CRITIC_MODE"]))
    if exp.get("VALUE_ALGO") != "vdn":
        parts.append(str(exp["VALUE_ALGO"]))
    if exp.get("OPPONENT_MODE", "random") != "random":
        parts.append(str(exp["OPPONENT_MODE"]))
    if exp.get("REWARD_SCALE", 1.0) != 1.0:
        parts.append(f"sc{int(exp['REWARD_SCALE'])}")
    if exp.get("DOUBLE_Q"):
        parts.append("dq")
    if exp.get("ATTACK_PENALTY", -0.02) != -0.02:
        parts.append("nopen" if abs(exp.get("ATTACK_PENALTY", -0.02)) < 1e-9 else "atk")
    if exp.get("APPROACH_COEF", 0.05) != 0.05:
        parts.append("appr0" if abs(exp.get("APPROACH_COEF", 0.05)) < 1e-9 else "appr")
    if exp.get("BASE_KL_COEF", 0.0) > 0:
        parts.append("kl")
    if (exp.get("QTRAN_OPT_WEIGHT", 1.0) != 1.0
            or exp.get("QTRAN_NOPT_WEIGHT", 0.1) != 0.1):
        parts.append("qaux")
    if (exp.get("EASY_MINUTES"), exp.get("HARD_MINUTES")) != (25.0, 30.0):
        parts.append(f"b{int(exp['EASY_MINUTES'])}{int(exp['HARD_MINUTES'])}")
    if (exp.get("DEAD_PENALTY", -1.0) <= -2.0 or exp.get("HP_SHAPING", 0.0) > 0
            or exp.get("GREEN_SHAPING", 0.0) > 0):
        parts.append("sh")
    if exp.get("ENEMY_HP_SHAPING", 0.0):
        parts.append("ehp")
    if exp.get("ADV_SHAPING", 0.0):
        parts.append("adv")
    if exp.get("FOCUS_SHAPING", 0.0):
        parts.append("focus")
    if exp.get("DETERMINISTIC_EVAL"):
        parts.append("det")
    return "_".join(parts) or "ctl"


def _propose(out, exp, changes, desc):
    new = dict(exp)
    new.update(changes)
    sig = _signature(new)
    if sig == _signature(exp):
        return
    if sig == _signature(DEFAULT_EXP):
        return  # plain baseline already covered by the control run
    for p in out:
        if _signature(dict(DEFAULT_EXP, **p["overrides"])) == sig:
            return
    overrides = {k: new[k] for k in DEFAULT_EXP
                 if new.get(k, DEFAULT_EXP[k]) != DEFAULT_EXP[k]}
    out.append({"tag": _tag_for(new), "desc": desc, "overrides": overrides})


def analyze(entry):
    summary = entry.get("summary") or {}
    exp = dict(DEFAULT_EXP)
    exp.update(entry.get("exp") or {})

    best = summary.get("best_sb")
    sbh = summary.get("sb_hard")
    sbe = summary.get("sb_easy")
    hb = _metrics(summary, "hard_base")
    hr = _metrics(summary, "hard_random")
    mix = exp.get("BASE_MIX_PROB", 0.5)
    shaping = (exp.get("DEAD_PENALTY", -1.0) <= -2.0
               or exp.get("HP_SHAPING", 0.0) > 0
               or exp.get("GREEN_SHAPING", 0.0) > 0)

    strengths, weaknesses, causes, proposals = [], [], [], []

    # --- what went well -------------------------------------------------------
    if best is not None:
        if best >= 0.95:
            strengths.append(f"S_B={best:.3f} — rất mạnh trước base (ngưỡng tốt ≥ 0.95)")
        elif best >= 0.85:
            strengths.append(f"S_B={best:.3f} — khá tốt, giữ được phần lớn sức mạnh trước base")
    if hb:
        if hb.get("win", 0) >= 0.99 and hb.get("death_pct", 100) < 20:
            strengths.append(f"Hard: thắng {_pct(hb.get('win')):.0f}%, chỉ chết {hb.get('death_pct', 0):.1f}%")
        if hb.get("kill_pct", 0) >= 95:
            strengths.append(f"Hard: kill {hb.get('kill_pct'):.1f}% — kiểm soát bản đồ tốt")
    if hr and hr.get("win", 0) >= 0.99 and hr.get("kill_pct", 0) >= 95:
        strengths.append(f"Áp đảo random: thắng {_pct(hr.get('win')):.0f}%, kill {hr.get('kill_pct'):.1f}%")
    if sbe is not None and sbe >= 0.85:
        strengths.append(f"Transfer easy→hard tốt: S_B {sbe:.3f}")

    # --- what did not ---------------------------------------------------------
    if best is not None:
        if best < 0.5:
            weaknesses.append(f"S_B={best:.3f} — gần như không cạnh tranh được với base")
        elif best < 0.7:
            weaknesses.append(f"S_B={best:.3f} — thua base rõ rệt")
    if hb:
        if hb.get("kill_pct", 100) < 50:
            weaknesses.append(f"Hard: kill chỉ {hb.get('kill_pct'):.1f}%")
        if hb.get("death_pct", 0) > 50:
            weaknesses.append(f"Hard: chết {hb.get('death_pct'):.1f}% — đổi quân quá nhiều")
        if hb.get("draw", 0) >= 0.5 or hb.get("mean_len", 0) >= 480:
            weaknesses.append(f"Policy thụ động: draw {_pct(hb.get('draw')):.0f}%, "
                              f"episode dài {hb.get('mean_len', 0):.0f} bước")
    if hr and hr.get("win", 1) < 0.9:
        weaknesses.append(f"Trước random chỉ thắng {_pct(hr.get('win')):.0f}% — tổng quát hoá kém")
    if sbe is not None and sbh is not None and sbh - sbe > 0.15:
        weaknesses.append(f"Khoảng cách hard ({sbh:.3f}) vs easy→hard ({sbe:.3f}) lớn — "
                          "policy easy không chuyển giao tốt")

    # --- likely causes --------------------------------------------------------
    if shaping:
        causes.append("Phạt chết -2 kèm shaping HP/green tạo tín hiệu âm liên tục khi giao chiến; "
                      "policy tối ưu bằng cách né tránh nên kill=0 và draw/timeout.")
    if mix >= 0.99:
        causes.append("Đối thủ 100% base làm phân phối hẹp; policy học bám base thay vì tổng quát hoá.")
    elif mix >= 0.7:
        causes.append("Mix 70/30 nghiêng về base: học được hành vi mạnh nhưng ít cơ hội thích nghi với random.")
    if exp.get("CRITIC_MODE") == "local":
        causes.append("Local critic chỉ thấy observation cục bộ; với 81 agent chia sẻ policy, "
                      "advantage nhiễu và học kém ổn định hơn central critic.")
    if exp.get("VALUE_ALGO") == "qmix":
        causes.append("QMIX mixer + hypernetwork cần nhiều dữ liệu hơn 55 phút; mixer có thể chưa hội tụ "
                      "nên Q-value bị lệch.")
    if exp.get("VALUE_ALGO") == "qplex":
        causes.append("QPLEX tách V_tot(s) và A_tot nên ổn định hơn QMIX, nhưng hypernetwork vẫn cần "
                      "đủ dữ liệu để hiệu chỉnh tỉ lệ giá trị.")
    if exp.get("CRITIC_MODE") == "coma":
        causes.append("COMA dùng counterfactual baseline Q(s,a_i) - E_pi[Q(s,a)]; baseline giảm phương sai "
                      "nhưng critic Q cần nhiều dữ liệu hơn V(s).")
    if exp.get("INIT_HARD_FROM_EASY") and sbe is not None and sbh is not None and sbe < sbh - 0.1:
        causes.append("Hard khởi tạo từ easy nhưng easy chưa đủ ổn định; hard khởi đầu lệch và transfer kém.")
    if exp.get("INIT_FROM_BASE"):
        causes.append("Base init tăng tốc hội tụ nhưng kéo hành vi về base, nên death cao hơn "
                      "khi chính base là đối thủ.")

    # --- follow-up experiments (priority order) -------------------------------
    # A shaping run that collapsed is a diagnosis run: only test removing shaping,
    # never stack new changes on top of the known-bad reward.
    if shaping:
        if best is not None and best < 0.7:
            _propose(proposals, exp,
                     {"DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0},
                     "Bỏ shaping để kiểm chứng nguyên nhân thụ động")
        return {"strengths": strengths, "weaknesses": weaknesses,
                "causes": causes, "proposals": proposals[:2]}

    if best is not None and best >= 0.93 and mix < 0.99:
        nm = min(1.0, round(mix + 0.15, 2))
        _propose(proposals, exp, {"BASE_MIX_PROB": nm}, f"Tăng tỉ lệ base lên {nm:.0%}")
    if best is not None and best < 0.95 and not exp.get("INIT_FROM_BASE"):
        _propose(proposals, exp, {"INIT_FROM_BASE": True}, "Khởi tạo từ base policy")
    if best is not None and best < 0.85 and exp.get("CRITIC_MODE") == "local":
        _propose(proposals, exp, {"CRITIC_MODE": "global"}, "Chuyển sang central critic (MAPPO)")
    if best is not None and best < 0.85 and exp.get("CRITIC_MODE") == "coma":
        _propose(proposals, exp, {"CRITIC_MODE": "global"}, "Quay lại central critic V(s) (MAPPO)")
    if best is not None and best < 0.6 and exp.get("VALUE_ALGO") in ("qmix", "qplex"):
        _propose(proposals, exp, {"VALUE_ALGO": "vdn"}, "Quay lại VDN để tách lỗi mixer")
    if (best is not None and best >= 0.93 and mix >= 0.99
            and not exp.get("INIT_HARD_FROM_EASY")):
        _propose(proposals, exp, {"INIT_HARD_FROM_EASY": True},
                 "Khởi tạo hard từ easy để giảm phương sai")

    return {"strengths": strengths, "weaknesses": weaknesses,
            "causes": causes, "proposals": proposals[:2]}
