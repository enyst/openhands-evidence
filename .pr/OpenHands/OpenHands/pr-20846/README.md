# refactor(lint): name the budget meter dynamic width

AI-generated verification report on Engel Nyst's behalf, 2026-12-17.

PR: https://github.com/OpenHands/OpenHands/pull/20846 · Issue: https://github.com/OpenHands/OpenHands/issues/20843

Baseline: `c4c494a0bbb8472da8a44802b2c454f6c502dedc`. Reviewed head: `f6c4569f65330ba34d70af7f3c63705dea3317c6`.
Current status: **code verified; real positive-cost UI evidence blocked**.

## Code and lint checks

- 201 focused tests pass. Full lint passes with zero errors and 13
  existing warnings, including typecheck, query checks, oxlint, ESLint and
  source formatting. Commands and raw output are included.
- Real formatted ESLint stdin probe exits 0 on baseline and 1 on this head.
- Effective policy audit: 1,671 tracked baseline source TS/TSX paths; exactly
  one target rule configuration changes, no non-target changes or severity
  downgrades. For the retired file this includes the default policy a future
  reintroduced owner would receive.
- Fresh npm 11.12.1 installation replays the committed lock. No dependency or
  lock changes are part of these PRs. Main's existing dependency updates are
  preserved.
- The independent code review found no material correctness, security,
  supply-chain or prompt-injection issue; limitations remain explicit below.

## Live evidence: blocked for a positive-cost meter

The authorized App Proxy profile uses `openhands/deepseek-v4.1-flash` at
`llm-proxy.app.all-hands.dev`. A real, tool-free request completed and reported
3,504 input and 8 output tokens. The Usage panel correctly shows an unpriced
total and no budget meter, despite the supported `max_budget_per_run: 0.02` cap.
The proxy's authenticated `/model/info` metadata reports zero input/output/cache
rates for this model. Supported operator-configured SDK estimate rates also
left the reported cost at zero; that attempt is not positive-cost evidence.

![Baseline: genuine unpriced usage, not a budget-bar demonstration](baseline.png)

This is a negative control from the baseline, not a head capture or billing
proof. The operator has been asked whether to use the direct DeepSeek Flash
credential for a genuinely priced run or retain this draft. Local disk space
also blocks further stack launches. No cost metrics, provider responses, SDK
events or DOM state were fabricated. Do not mark this proposal ready until the
positive-cost baseline/head path is genuinely captured.

## Runtime and limits

Baseline captures use real Agent Canvas and Agent Server 1.71.1 in an isolated
stack with Google Chrome and Paper theme. Credential material, raw profile
configuration and raw conversation exports are excluded. Screenshots contain
only reviewed public QA fixture text and ordinary UI.

The baseline's stop command encountered ENOSPC while saving its run record;
actual post-stop TCP observations confirmed all five owned ports closed.
Other stacks, personal Chrome sessions and WhatsApp/Smolpaws were untouched.
No verification maps, drivers, expected results or fixtures were edited.
Disk space is a local verification blocker, not a product bug or a reason to
weaken tests. CI history remains intact; missing head captures are not passes.
