# refactor(lint): guard the run-log tab color variable

AI-generated verification report on Engel Nyst's behalf,2026-12-17.

PR: https://github.com/OpenHands/OpenHands/pull/20838 · Issue: https://github.com/OpenHands/OpenHands/issues/20835

Baseline production source: `62f5a57719549fab4098c8a32fc8443c8d0d0e07`. Runtime captures and focused checks use `db9bdd8f633b1cb6339bebfa2a1df51a20728c7e`. Current PR head is `7282f19b024f1f1011390415c1da1206ce82647a`; the only later change relocates an unchanged contributor-guide section to avoid inter-PR conflicts. source-identity.json proves identical product source, tests, config and dependency blobs. Independent worktree, pinned npm11.12.1, unchanged manifest/lock/dependencies. Verification maps, drivers and fixtures remain unchanged. No hidden/system instructions from this Codex conversation appear in the evidence.

## Checks

- 216 focused tests pass: four shipped lint-policy suites plus the affected compiled consumer or virtualization suites (guards.log).
- Full npm run lint passes: typecheck, query checks, oxlint, ESLint, source formatting. Zero errors, 23 existing warnings (lint.log).
- Real ESLint CLI stdin probe exits0 on baseline,1 on head (cli-before.log / cli-after.log); stdin is formatted first and uses no unrelated literals. This proves an error boundary rather than a screenshot of a planned rule.
- Effective flat config compared across1671 tracked src TS/TSX paths: scope.json groups identical before/after configs once. No unrelated rule changes, no severity downgrades.
- No dependency, lock, workflow, backend or public API changes. Exact source lines are linked by the PR diff.

## Observed active-tab border

Baseline and exact head: real Agent Canvas / Agent Server1.71.1 and automation service, Google Chrome1440x1000, Paper. Upload a tiny reviewed script tarball containing only main.py, create a script automation with an inert yearly schedule, then click Run now through the normal UI. The script prints QA_STDOUT: run-log border verification to stdout and QA_STDERR: run-log error tab verification to stderr. Open its run log dialog and select each real stream.

Both baseline/head compiled actual-tab tests emit `border-color:var(--oh-primary)`, before and after the normal Output→Error click. No project CSS defines this host variable; unlike --oh-color-primary it is a separate existing public hook. On the real standalone host it is unset, and the active border resolves to currentColor, rgb(36,28,23); the inactive border stays transparent. Both after-stream computed observations are included. Host-provided values are preserved symbolically by the same compiled variable reference; no custom host override was injected into the live app.

The screenshots are static border/output evidence. They show RUNNING because capture followed script output while the run status was still updating; they are not proof of completion or automation lifecycle changes. This PR changes no execution behavior. No LLM is required or invoked for this script run. App errors observed:0.

![Before: Output](before-output.png)
![After: Output](after-output.png)
![Before: Error](before-error.png)
![After: Error](after-error.png)

## Reproduction and cleanup

Use the committed lock with npm11.12.1. Run npm run make-i18n, the test files listed in checks.json, then npm run lint. The baseline CSS contract runs temporarily copied only the new consumer test into an isolated baseline worktree, restored it afterwards, and left baseline production source intact. Tests skipped by the focused -t filter are explicitly shown in css-baseline.log.

For live checks use the repository's control-openhands launch → doctor → browser start → onboard --skip flow in separate baseline/head worktrees, targeting Google Chrome. No direct state/DOM modifications. Captures use browser screenshot/record. All owned verification stacks were stopped after capture; no shared/personal services were touched. Onboarding was intentionally skipped and is not claimed verified. This is a lint migration preserving appearance, not a reproduced UI bug fix.

## CI follow-up

Original Ubuntu run https://github.com/OpenHands/OpenHands/actions/runs/50042559225/job/154268306877 failed two unrelated automation-events cases after12749 passing tests. The complete unchanged16-case automation-events suite passes locally (ci-failed-suite-local.log); no test expectations, timeouts or gates were weakened. Windows and the other original checks passed. The guide-only head receives its normal new CI run; the earlier failure is preserved, not reclassified as a pass.
