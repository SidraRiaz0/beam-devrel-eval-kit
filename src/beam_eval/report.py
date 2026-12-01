"""Build results/results.json and results/results.md from results/traces/.

Usage:
  PYTHONPATH=src python3 -m beam_eval.report --traces results/traces --out results

Rows with an unscored dimension show a blank total; the report never
invents a score. Family averages cover scored tasks only.
"""
import argparse
import json
import os

from beam_eval.scorers import WEIGHTS, weighted_total


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--traces", default="results/traces")
    ap.add_argument("--out", default="results")
    args = ap.parse_args()

    rows = []
    for name in sorted(os.listdir(args.traces)):
        if not name.endswith(".json"):
            continue
        with open(os.path.join(args.traces, name), encoding="utf-8") as f:
            t = json.load(f)
        scores = t.get("scores", {})
        rows.append({
            "task": t["task"],
            "model": t.get("model"),
            "date": t.get("date"),
            "temperature": t.get("temperature"),
            "prompt_tokens": (t.get("usage") or {}).get("prompt_tokens"),
            "completion_tokens": (t.get("usage") or {}).get("completion_tokens"),
            "scores": scores,
            "total_out_of_40": weighted_total(scores),
        })
    os.makedirs(args.out, exist_ok=True)
    with open(os.path.join(args.out, "results.json"), "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2)

    lines = ["# Beam DevRel Eval Kit — results", "",
             "| Task | Total / 40 | Runnable | Correctness | Clarity | Hallucination | Tokens in / out |",
             "|---|---|---|---|---|---|---|"]
    for r in rows:
        s = r["scores"]
        total = r["total_out_of_40"]
        lines.append(
            "| %s | %s | %s | %s | %s | %s | %s / %s |" % (
                r["task"], total if total is not None else "-",
                s.get("runnable", "-"), s.get("correctness", "-"),
                s.get("clarity", "-"), s.get("hallucination", "-"),
                r["prompt_tokens"], r["completion_tokens"]))
    lines += ["", "Scored tasks: %d of %d. Totals appear only when all four "
              "dimensions are scored; clarity is human judged." %
              (sum(1 for r in rows if r["total_out_of_40"] is not None),
               len(rows)), ""]
    with open(os.path.join(args.out, "results.md"), "w", encoding="utf-8") as f:
        f.write(chr(10).join(lines))
    print("wrote", len(rows), "rows to", args.out)


if __name__ == "__main__":
    main()
