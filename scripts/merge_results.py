"""Merge the two per-notebook results_A.json files into one submission file.

Usage:
  python scripts/merge_results.py value_results_A.json policy_results_A.json -o results_A.json

The submitted results_A.json is required to contain the official results of BOTH
algorithms; each notebook writes its own file in its Kaggle output.
"""
import argparse
import json


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("value", help="results_A.json from A_value_based")
    ap.add_argument("policy", help="results_A.json from A_policy_based")
    ap.add_argument("-o", "--output", default="results_A.json")
    args = ap.parse_args()

    runs = []
    for path in (args.value, args.policy):
        with open(path, encoding="utf-8") as f:
            runs.append(json.load(f))

    merged = {"eval_seed": runs[0].get("eval_seed"), "algorithms": runs}
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(merged, f, indent=2, ensure_ascii=False)
    print("wrote", args.output, "| algorithms:", [r.get("algorithm") for r in runs])


if __name__ == "__main__":
    main()
