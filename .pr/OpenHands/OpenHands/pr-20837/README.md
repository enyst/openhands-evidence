# refactor(css): give virtual rows named geometry variables

AI-generated verification report on Engel Nyst's behalf,2026-12-17.

PR: https://github.com/OpenHands/OpenHands/pull/20837 · Issue: https://github.com/OpenHands/OpenHands/issues/20834

Baseline production source: `62f5a57719549fab4098c8a32fc8443c8d0d0e07`. Runtime captures and focused checks use `faafc50bfe5445cdad0b6e9e4a41d2c94d3773e7`. Current PR head is `32c94de1167333896639aa956b694dbfd17fe393`; the only later change relocates an unchanged contributor-guide section to avoid inter-PR conflicts. source-identity.json proves identical product source, tests, config and dependency blobs. Independent worktree, pinned npm11.12.1, unchanged manifest/lock/dependencies. Verification maps, drivers and fixtures remain unchanged. No hidden/system instructions from this Codex conversation appear in the evidence.

## Checks

- 232 focused tests pass: four shipped lint-policy suites plus the affected compiled consumer or virtualization suites (guards.log).
- Full npm run lint passes: typecheck, query checks, oxlint, ESLint, source formatting. Zero errors, 15 existing warnings (lint.log).
- Real ESLint CLI stdin probe exits0 on baseline,1 on head (cli-before.log / cli-after.log); stdin is formatted first and uses no unrelated literals. This proves an error boundary rather than a screenshot of a planned rule.
- Effective flat config compared across1671 tracked src TS/TSX paths: scope.json groups identical before/after configs once. No unrelated rule changes, no severity downgrades.
- No dependency, lock, workflow, backend or public API changes. Exact source lines are linked by the PR diff.

## Observed rendering and scrolling

Baseline and exact head: real Agent Canvas / Agent Server1.71.1 and Google Chrome1440x1000, Paper. Create an isolated local conversation through POST /api/conversations with tools empty and an unused loopback LLM definition; append165 genuine user messages through POST /api/conversations/{id}/events with `role:user`, text QA history row001 through165, and `run:false`. This is the official client's supported send-without-run path. There is no model execution, fabricated assistant event, patched DOM, mocked service, or interception.

Open the conversation and repeatedly scroll its normal chat container to the top to page in history until the unchanged150-row virtualization threshold is reached. Record a short scroll down, to row165, and back. Both top captures show row001; both bottom captures show row165.

| Actual desktop measurement | Baseline | Head |
| --- | --- | --- |
| Total list height |12540px|12540px|
| Scroll height |12604px|12604px|
| Top/bottom mounted rows |18 /18|18 /18|
| Bottom scrollTop |11846|11846|
| Viewport client height |758|758|
| Shell position/flexShrink |relative /0|relative /0|
| Row position/top/left |absolute /0px /0px|absolute /0px /0px|

The after-head named height variable resolves to12540px; a remounted row's full translateY(11172px) produces matrix(1,0,0,1,0,11172). The ordinary regression suite exercises nonzero scroll margins, measured changes, anchoring, thresholds, plain and read-only lists. No new behavior is claimed for unavailable ACP/delegation scenarios; all branches share the existing renderer and its tests.

[Before scroll,4.8seconds](before-scroll.mp4) · [After scroll,4.8seconds](after-scroll.mp4)

![Before: oldest rows](before-top.png)
![After: oldest rows](after-top.png)
![Before: newest rows](before-bottom.png)
![After: newest rows](after-bottom.png)
![Head:390x844phone viewport](after-phone.png)

Phone capture checks head responsiveness only; it is not a baseline comparison. The app correctly shows that no LLM profile has been configured: this presentation/history test does not send an agent run. No model-success claim is made. App errors observed:0.

## Reproduction and cleanup

Use the committed lock with npm11.12.1. Run npm run make-i18n, the test files listed in checks.json, then npm run lint. The baseline CSS contract runs temporarily copied only the new consumer test into an isolated baseline worktree, restored it afterwards, and left baseline production source intact. Tests skipped by the focused -t filter are explicitly shown in css-baseline.log.

For live checks use the repository's control-openhands launch → doctor → browser start → onboard --skip flow in separate baseline/head worktrees, targeting Google Chrome. No direct state/DOM modifications. Captures use browser screenshot/record. All owned verification stacks were stopped after capture; no shared/personal services were touched. Onboarding was intentionally skipped and is not claimed verified. This is a lint migration preserving appearance, not a reproduced UI bug fix.
