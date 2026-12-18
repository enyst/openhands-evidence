# Budget meter: same geometry, named width

AI-generated verification on Engel Nyst's behalf, 2026-12-18.

PR: https://github.com/OpenHands/OpenHands/pull/20846 · Issue: https://github.com/OpenHands/OpenHands/issues/20843

Baseline `c4c494a0bbb8472da8a44802b2c454f6c502dedc`; current source `f6c4569f65330ba34d70af7f3c63705dea3317c6`.

Real standalone Agent Canvas, Agent Server/SDK 1.71.1, installed Google Chrome, Paper theme. Both sides use direct `deepseek/deepseek-flash`, verified against the authenticated provider model list. Engel explicitly authorized this provider for the budget proof. Each tool-free task requests only `QA_BUDGET_DONE`, with two iterations, 128 output tokens and a $0.02 execution cap. No private file or tool access; no synthetic metrics, events, responses or DOM edits.

The recorded accumulated costs are SDK estimates from real model usage, not provider invoices. Canvas labels that limitation. Both totals are below $0.0002; four-decimal currency formatting can make different tiny caps look equal. `observations.json` records the full-precision costs and cap arithmetic.

For each completed conversation, supported `PATCH /api/conversations/<id>` sets `max_budget_per_run = recordedCost / targetFraction`. This changes only the cap after the run; it never changes recorded spending. Reload and open the real Usage panel from the conversation menu. Read real computed geometry, then capture. After checking, remove the cap and verify no meter remains.

| State | Baseline | PR head |
|---|---|---|
| 50% | Half width, foreground | Half width, foreground |
| 90% | 90% width, status-error | 90% width, status-error |
| 125% | Full width, **125%** text | Full width, **125%** text |
| Phone 90% | 90% width, no page overflow | 90% width, no page overflow |
| Cap removed | No meter | No meter |

## Before / after: 50%
![Before: 50%](before-50-1440x1000.png)
![After: 50%](after-50-1440x1000.png)

## Before / after: over cap
![Before: full bar, 125% text](before-125-1440x1000.png)
![After: full bar, 125% text](after-125-1440x1000.png)

## Phone
![Before: phone 90%](before-90-390x844.png)
![After: phone 90%](after-90-390x844.png)

Desktop 90% captures are also included. Baseline uses inline `width`; the head's same percentage is stored in `--budget-progress-width` and consumed by the compiled class. Actual bar geometry and color match. The existing App Proxy zero/unpriced capture remains a separately labeled negative control in the parent evidence directory; it is not the positive-meter proof.

Local 201 focused tests and full lint passed at this unchanged source. Current CI and review gates remain visible on the PR; no merge is claimed. No new dependency, lockfile, backend contract or verification-map change.
