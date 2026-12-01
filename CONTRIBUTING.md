# Contributing

- Keep task inputs fictional and self contained. No real API keys, no
  private customer material, no live service credentials in `tasks/`.
- Every task folder needs `task.md` with input, expected output or
  acceptance criteria, and a checker that can pass or fail without a
  human where possible. Clarity stays human judged, on the fixed rubric
  in the README.
- Do not edit `results/` by hand. It is generated from `results/traces/`.
- Record model, date, temperature, and prompt version with every run.
