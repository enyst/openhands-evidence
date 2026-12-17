# refactor(lint): protect Pre appearance through variants

AI-generated verification report on Engel Nyst's behalf,2026-12-17.

PR: https://github.com/OpenHands/OpenHands/pull/20836 · Issue: https://github.com/OpenHands/OpenHands/issues/20833

Baseline production source: `62f5a57719549fab4098c8a32fc8443c8d0d0e07`. Exact tested PR source: `ca8bf2be141cc1ce77713cc36e5aa825b794b147`. Independent worktree, pinned npm11.12.1, unchanged manifest/lock/dependencies. Verification maps, drivers and fixtures remain unchanged. No hidden/system instructions from this Codex conversation appear in the evidence.

## Checks

- 197 focused tests pass: four shipped lint-policy suites plus the affected compiled consumer or virtualization suites (guards.log).
- Full npm run lint passes: typecheck, query checks, oxlint, ESLint, source formatting. Zero errors, 24 existing warnings (lint.log).
- Real ESLint CLI stdin probe exits0 on baseline,1 on head (cli-before.log / cli-after.log); stdin is formatted first and uses no unrelated literals. This proves an error boundary rather than a screenshot of a planned rule.
- Effective flat config compared across1671 tracked src TS/TSX paths: scope.json groups identical before/after configs once. No unrelated rule changes, no severity downgrades.
- No dependency, lock, workflow, backend or public API changes. Exact source lines are linked by the PR diff.

## Observed rendering

Baseline and exact head: real Agent Canvas / Agent Server1.71.1, Google Chrome1440x1000, Paper theme. Open conversation > header menu > Show Agent Tools & Metadata > System Message. The first empty-conversation attempt had no prompt action; adding one genuine user event with `run:false` supplied the normal prerequisite. The final dialog was opened normally.

The compared computed font size12px, monospace family, line-height19.5px, color rgb(81,69,60), padding12px and transparent background are identical (computed.json). The baseline and head also pass the same compiled actual-consumer test for SkillContent, HookMatcherContent and SystemMessageContent, including framed background, radius, overflow and border. Skill and hook variants are covered by that consumer test rather than a separate live screenshot.

![Before: system message](before.png)
![After: system message](after.png)

The visible screenshot text is the public SDK default template prefix, verified against the public v1.71.1 snapshot linked in public-prompt-provenance.json, blob59f360b40891914fdbf14e5148fb27de766a0f66. No private prompt, model credential or conversation export is published.

## Reproduction and cleanup

Use the committed lock with npm11.12.1. Run npm run make-i18n, the test files listed in checks.json, then npm run lint. The baseline CSS contract runs temporarily copied only the new consumer test into an isolated baseline worktree, restored it afterwards, and left baseline production source intact. Tests skipped by the focused -t filter are explicitly shown in css-baseline.log.

For live checks use the repository's control-openhands launch → doctor → browser start → onboard --skip flow in separate baseline/head worktrees, targeting Google Chrome. No direct state/DOM modifications. Captures use browser screenshot/record. All owned verification stacks were stopped after capture; no shared/personal services were touched. Onboarding was intentionally skipped and is not claimed verified. This is a lint migration preserving appearance, not a reproduced UI bug fix.
