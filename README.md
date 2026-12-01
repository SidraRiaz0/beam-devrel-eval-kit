# Beam DevRel Eval Kit

A public, reproducible harness that scores Reflection Beam
(`Beam-1.0-501B-A23B`) on 30 real DevRel tasks and publishes the harness,
prompts, traces, and results.

Status: local scaffold, built 2026-11-29 from the draft scaffold in
`beam-devrel-eval-kit-scaffold.md`. No repo created, nothing published,
no Beam run made yet. Notion Project 1 is Building; this is the local
scaffold ready to push to whichever repo home Sidra picks.

## What it measures

30 tasks in 6 families of 6:

- A. Fix a broken code sample (A01-A06)
- B. Write a quickstart (B01-B06)
- C. Triage a GitHub issue (C01-C06)
- D. Changelog to workshop exercise (D01-D06)
- E. Review a pull request (E01-E06)

Each task is scored 0-4 on four dimensions, weighted to 40:

- Runnable code, weight 3
- Correctness, weight 3
- Clarity, weight 2 (human judgement on a fixed rubric)
- Hallucination, weight 2

Report per-family averages and the overall average, plus token use per
task (input / output). Record Beam version, date, temperature, and prompt
version with every run.

## How to run

Do not run Beam locally. The BF16 checkpoint is about 1 TB.

1. Sign up at platform.reflection.ai and create an API key.
2. Copy `.env.example` to `.env` and set `REFLECTION_API_KEY` and
   `REFLECTION_BASE_URL` (the OpenAI-compatible endpoint from the
   Reflection platform docs; no default is baked in, so a wrong guess
   cannot silently hit the wrong host).
3. `python3 -m beam_eval.runner --tasks tasks --out results`
   (run from the repo root; add `src` to `PYTHONPATH`, see below)
4. `python3 -m beam_eval.report --traces results/traces --out results`
5. Read `results/results.md`. Traces stay in `results/traces/`.

Mock run, no API key needed (verifies the harness end to end):

```
PYTHONPATH=src python3 -m beam_eval.runner --mock --tasks tasks --out results
PYTHONPATH=src python3 -m beam_eval.report --traces results/traces --out results
```

The mock run writes one trace per task with a placeholder answer and
scores only what can be checked without a model. It proves the file
layout, the scorer, and the report builder work. It is not a Beam result.

## Fictional API

All task inputs use one neutral fictional API, the Fictional Library API
(`https://api.fictional-library.example`), with fictional endpoints
`/books`, `/books/{id}`, `/loans`, and `/webhooks`. No real company,
product, or private Breaking AI / Brand DNA material is used in the
first public run, as recommended in the scaffold.

## Results

No results yet. The first real run fills `results/results.json` and
`results/results.md` with one row per task.

## Contributing

See CONTRIBUTING.md. License: Apache 2.0, matching the Beam weights.
