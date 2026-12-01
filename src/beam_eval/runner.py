"""Run the 30 tasks through Beam (or --mock) and save one trace per task.

Usage:
  PYTHONPATH=src python3 -m beam_eval.runner --tasks tasks --out results
  PYTHONPATH=src python3 -m beam_eval.runner --mock --tasks tasks --out results
  PYTHONPATH=src python3 -m beam_eval.runner --task A01 --out results
    (one task only, for the 1 task per day plan)

A trace is results/traces/<task-id>.json with the prompt, the raw
answer, token usage, model, temperature, and prompt version. The mock
mode writes a placeholder answer and scores nothing; it exists to
verify the harness end to end without an API key.
"""
import argparse
import json
import os
from datetime import date

from beam_eval import client
from beam_eval.scorers import empty_scores


def _load_text(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def _tasks(tasks_dir):
    out = []
    for name in sorted(os.listdir(tasks_dir)):
        task_md = os.path.join(tasks_dir, name, "task.md")
        if os.path.isfile(task_md):
            out.append((name, _load_text(task_md)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tasks", default="tasks")
    ap.add_argument("--out", default="results")
    ap.add_argument("--mock", action="store_true")
    ap.add_argument("--task", default=None,
                    help="Run one task only, e.g. A01 (for the 1 task per day plan)")
    ap.add_argument("--temperature", type=float, default=0.2)
    args = ap.parse_args()

    client.load_env()
    system = _load_text("prompts/system.md")
    family = _load_text("prompts/task-family.md")
    prompt = system + "\n\n" + family
    traces_dir = os.path.join(args.out, "traces")
    os.makedirs(traces_dir, exist_ok=True)

    for task_id, task_md in _tasks(args.tasks):
        if args.task and task_id != args.task:
            continue
        if args.mock:
            answer = "[MOCK] No Beam call made. Replace with a real run."
            usage = {"prompt_tokens": 0, "completion_tokens": 0}
        else:
            answer, usage = client.complete(
                prompt, task_md, temperature=args.temperature)
        trace = {
            "task": task_id,
            "model": client.MODEL,
            "date": str(date.today()),
            "temperature": args.temperature,
            "prompt_version": "system.md v1 + task-family.md v1",
            "usage": usage,
            "answer": answer,
            "scores": empty_scores(),
        }
        with open(os.path.join(traces_dir, task_id + ".json"),
                  "w", encoding="utf-8") as f:
            json.dump(trace, f, indent=2)
        print("wrote", task_id)


if __name__ == "__main__":
    main()
