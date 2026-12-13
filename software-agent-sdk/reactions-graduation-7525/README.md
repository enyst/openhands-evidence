# Reactions graduation (OpenHands/software-agent-sdk#7525)

Live runs of the verify-agent-server map against the PR branch, DeepSeek model, 2026-12-13.

| Folder | Run | Result |
|---|---|---|
| F37 | `map run --file F37 --fresh --record` | 11/11 pass (catalog, picked, REST without a switch, agent react tool, what the model sees, TS client) |
| F18 | `--only F18.experimental-features,F18.experimental-switch,F18.ts-client,F18.corrupted-files` | pass, except `F18.ts-client`, which fails on its first assert (conversation schema lists `max_budget_per_run`), drift that is on main too |
| F18-ts-experimental | the experimental-feature lines moved into `F18.ts-client`, run on their own | pass |
| F36 | `--only F36.runtime-env,F36.reaction` | pass |
| F38 | `--only F38.flag-gates` | pass |
| F39 | `--only F39.reaction-quotes-edit` | pass |
| F40 | `--only F40.runtime-env` | pass |
