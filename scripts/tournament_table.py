"""Build the round-robin table from downloaded tournament shard outputs."""
import glob
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PARTS = ROOT / "experiments" / "tournament" / "parts"
OUT = ROOT / "reports" / "tournament_round_robin.md"

MODELS = [("mappo_geo", "geo.pt"), ("qtran_floor_b16", "qtran.pt"), ("mappo_geo_combat", "geocombat.pt"),
          ("maddpg_selfplay", "maddpg.pt"), ("vdn_geo_shaping", "vdnshaping.pt"),
          ("mappo_geo_sym", "geosym.pt"), ("mappo_geo_imit03", "imit03.pt"),
          ("ippo_geo_combat", "ippocombat.pt"), ("ippo_geo", "ippo.pt"),
          ("mappo_heur13c_combat", "heur13c.pt"), ("qmix_v19", "v19.pt"),
          ("mappo_geo_sym_floor", "geosymfloor.pt")]
NAMES = [m[0] for m in MODELS]
N = len(NAMES)
TEAM = 81

# cells[(i, j)] = dict(games, wins, draws, losses, kills, deaths)
cells = {}
for path in glob.glob(str(PARTS / "*.json")):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    for rec in data.get("pairs", []):
        i, j = rec["i"], rec["j"]
        g = rec["games"]
        cells[(i, j)] = dict(games=g, wins=rec["a_wins"], draws=rec["draws"], losses=rec["a_losses"],
                             kills=rec["a_kills"], deaths=rec["a_deaths"])
        cells[(j, i)] = dict(games=g, wins=rec["a_losses"], draws=rec["draws"], losses=rec["a_wins"],
                             kills=rec["a_deaths"], deaths=rec["a_kills"])


def sb(cell):
    g = max(1, cell["games"])
    w = cell["wins"] / g
    d = cell["draws"] / g
    kill = 100 * cell["kills"] / (TEAM * g)
    death = 100 * cell["deaths"] / (TEAM * g)
    return 0.8 * (w + 0.5 * d) + 0.2 * (kill - death + 100) / 200, w, d, kill, death


lines = ["# Round-robin tournament — top 11 experiments + QMIX v19", "",
         "Hard, 25 seed pairs per matchup (each seed played from both sides), greedy actions, 500 cycles.",
         "Cell = `W/D/L · K/D` of the row model against the column model (50 games per cell).",
         "`S_B` follows the Subtask B formula with the column model as the baseline opponent.", ""]

# win-rate matrix
header = "| model | " + " | ".join(NAMES) + " | row S_B |"
lines += [header, "|" + "---|" * (N + 2)]
row_scores = {}
for i in range(N):
    cells_txt = []
    sbs = []
    for j in range(N):
        if i == j:
            cells_txt.append("—")
            continue
        c = cells.get((i, j))
        if not c:
            cells_txt.append("?")
            continue
        s, w, d, _, _ = sb(c)
        sbs.append(s)
        kd = c["kills"] / c["deaths"] if c["deaths"] else float(c["kills"])
        cells_txt.append(f"{c['wins']}/{c['draws']}/{c['losses']} · {kd:.2f}")
    score = sum(sbs) / len(sbs) if sbs else float("nan")
    row_scores[i] = score
    lines.append(f"| **{NAMES[i]}** | " + " | ".join(cells_txt) + f" | **{score:.3f}** |")

lines += ["", "## Detailed per-pair S_B (row model vs column model)", ""]
lines += ["| model | " + " | ".join(NAMES) + " |", "|" + "---|" * (N + 1)]
for i in range(N):
    vals = []
    for j in range(N):
        if i == j:
            vals.append("—")
        else:
            c = cells.get((i, j))
            vals.append(f"{sb(c)[0]:.2f}" if c else "?")
    lines.append(f"| **{NAMES[i]}** | " + " | ".join(vals) + " |")

lines += ["", "## Row ranking by mean S_B across opponents", ""]
lines += ["| rank | model | mean S_B | games |", "|---:|---|---:|---:|"]
for rank, i in enumerate(sorted(range(N), key=lambda k: -row_scores[k]), 1):
    games = sum(cells[(i, j)]["games"] for j in range(N) if j != i and (i, j) in cells)
    lines.append(f"| {rank} | {NAMES[i]} | {row_scores[i]:.3f} | {games} |")

missing = [f"{NAMES[i]} vs {NAMES[j]}" for i in range(N) for j in range(i + 1, N) if (i, j) not in cells]
if missing:
    lines += ["", f"_{len(missing)} cặp chưa có dữ liệu: {', '.join(missing[:10])}_"]

OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("wrote", OUT, "| pairs", len(cells) // 2, "| missing", len(missing))
