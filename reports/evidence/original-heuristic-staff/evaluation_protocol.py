# Run cell from the original evaluation notebook.
# Requires the official evaluation helpers and HEURISTIC from setup.
import base64
from pathlib import Path

Path('/kaggle/working/heuristic_policy.pt').write_bytes(base64.b64decode(HEURISTIC))
base_candidates = list(Path('/kaggle/input').rglob('base_policy_hard.pt'))
if not base_candidates:
    raise FileNotFoundError('Could not locate base_policy_hard.pt in the attached baseline model')
print('Baseline:', base_candidates[0], flush=True)
heuristic = load_policy('/kaggle/working/heuristic_policy.pt')
baseline = load_policy(str(base_candidates[0]))
results = []
for setting, episodes in [('easy', 20), ('hard', 50)]:
    print('Starting', setting, episodes, 'episodes', flush=True)
    result = evaluate(heuristic, baseline, setting, n_episodes=episodes)
    results.append(result)
    print(fmt(result), flush=True)
    Path('/kaggle/working/heuristic_results.json').write_text(json.dumps(results, indent=2))
