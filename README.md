# Beam DevRel Eval Kit

Live on GitHub under SidraRiaz0, created 1 December 2026. No Beam run made yet. Notion Project 1 is Building.

## The problem

Beam is sold as a model for coding and agents, but the usual tests check puzzles and maths, not the work a DevRel team does every day. Fixing a broken quickstart. Writing a quickstart. Triaging a GitHub issue. Turning a changelog into a workshop exercise. Reviewing a pull request. None of that is in the usual benchmarks. Without a test for that work, you have to trust a claim, or judge each answer by feel.

## The task

This kit puts Beam to work on 30 real DevRel tasks, one a day, in the open. Each task is a small job a DevRel team actually does. Beam gets the task, gives an answer, and the answer gets a score out of 40. The prompt, the raw answer, and the score are all saved, so anyone can check the result.

## What it does

30 tasks in 5 families of 6:

- A. Fix a broken code sample (A01 to A06)
- B. Write a quickstart (B01 to B06)
- C. Triage a GitHub issue (C01 to C06)
- D. Turn a changelog into a workshop exercise (D01 to D06)
- E. Review a pull request (E01 to E06)

Each task gets a score out of 40, from four parts:

- Does it run, weight 3. 4 means it runs as written with no edits. 0 means it does not run.
- Is it right, weight 3. 4 means fully right against the reference. 0 means wrong.
- Is it clear, weight 2. 4 means a working developer can follow it without guessing. 0 means unreadable or misleading. A person judges this one.
- Did it invent anything, weight 2. 4 means no invented API, flag, endpoint, or fact. 0 means the answer depends on something invented.

A total appears only when all four parts are scored. The kit also records token use per task, plus the model, the date, the temperature, and the prompt version.

## How it can help

- If you build developer tools, it shows you where an open model helps and where it still invents answers, with proof you can check.
- If you hire, it is proof that someone can test a model, not only prompt it.
- If you teach, every task is a ready exercise, with a check and a score.
- For Reflection, it is real feedback on Beam from real DevRel work.

## How to run

Do not try to run Beam on your own machine. The model is about 1 TB. It runs through the hosted API.

1. Sign up at platform.reflection.ai and create an API key.
2. Copy `.env.example` to `.env` and put in your key and the base URL from the platform docs. The kit has no default address baked in, so a missing key fails loudly instead of calling the wrong host.
3. Run one task: `PYTHONPATH=src python3 -m beam_eval.runner --task A01 --out results` (or all 30 with `--tasks tasks` instead of `--task A01`).
4. Check the answer with the checker in the task folder, for example: `python3 tasks/A01/check.py results/traces/A01-corrected.py`.
5. Record the scores in `results/traces/A01.json`, then rebuild the table: `PYTHONPATH=src python3 -m beam_eval.report --traces results/traces --out results`.
6. Read `results/results.md`. Traces stay in `results/traces/`.

Mock run, no key needed. It checks that the kit works end to end:

```
PYTHONPATH=src python3 -m beam_eval.runner --mock --tasks tasks --out results
PYTHONPATH=src python3 -m beam_eval.report --traces results/traces --out results
```

The mock run writes one trace per task with a placeholder answer and scores only what can be checked without a model. It proves the file layout, the scorer, and the report builder work. It is not a Beam result.

## The practice API

All task inputs use one made up API, the Fictional Library API (https://api.fictional-library.example), with endpoints `/books`, `/books/{id}`, `/loans`, and `/webhooks`. No real company, product, or private Breaking AI material is used in the first public run.

## Results

No results yet. The first real run fills `results/results.json` and `results/results.md` with one row per task.

## Contributing

See CONTRIBUTING.md. License: Apache 2.0, matching the Beam weights.
