# Current-main refresh: PR #20667

[OpenHands/OpenHands#20667](https://github.com/OpenHands/OpenHands/pull/20667), refreshed 14 December 2026 after #20649 merged.

Source head: `553efeb0a6ed07ac57769bcca0b1bfbe72484447`. Main merged into the branch: `2bcdbf70e2c5acbc846c335a47ff2cfdad26406f`. Previous head: `066e528cf305203471100b2a6ef5c5b55a16e392`.

The conflict was in the exact inline-style backlog. Only four owners remain warning-only: virtualized messages, budget progress, Cloud new-conversation menus and the Super Admin setup guide. Both overflow popovers migrated by #20649 remain errors. No product files change relative to current main.

| Verification | Observed result |
| --- | --- |
| Guard tests on current lock | 171 passed across four collected files |
| Full lint/typecheck/query-return/oxlint/format checks | Pass; 24 warnings, zero errors |
| Existing overflow error probes with the stale six-owner warning list | Two failures reproduced |
| Effective config comparison | 1,650 tracked TS/TSX files; 1,608 warning-to-error transitions; zero downgrades |
| Remaining warning owners | Four exact paths |
| Embedding root API and syntax palette boundary | Preserved |

Reproduce using the committed lock with npm 11.12.1:

```sh
npm ci
npm run make-i18n
npx vitest run __tests__/scripts/arbitrary-values-lint.test.ts __tests__/scripts/inline-styles-lint.test.ts __tests__/scripts/static-classes-lint.test.ts __tests__/scripts/raw-colors-lint.test.ts __tests__/scripts/restyle-lint.test.ts
npm run lint
```

The selected paths collect four suites on current main, following its test consolidation. See [guard-tests.log](guard-tests.log), [lint.log](lint.log), [overlap-regression.log](overlap-regression.log) and [verification.json](verification.json) for actual output, scope counts and source hashes. Local worktree paths and trailing blank lines are normalized. The effective-config audit enumerates `git ls-files src/` TS/TSX paths and compares `ESLint.calculateConfigForFile` between current main and the refreshed tree.

No new runtime UI capture or LLM call is needed for this tooling-only conflict resolution. The December 12 report remains historical evidence for the original head; this refresh report supersedes its source/counts. No new media was uploaded. GitHub CI is checked separately on the new head; these are local verification results.

AI-generated verification on Engel Nyst’s behalf.

## CI isolation follow-up

Full Ubuntu CI on `db5d0e5e92d9813c7873ec254449bf032eb9851d` failed first in ExtensionsMobileHub, then in two Cloud suites after one bounded retry. The retry had 12,415 passing tests and nine failures; seven Cloud git requests received `401 NoCredentialsError` rather than their MSW responses, and two mobile-hub flag assertions failed. Relevant product source and fixtures were unchanged from main. All 143 Cloud tests across 23 files passed locally in the original VM classification, so local isolation alone did not reproduce the full-CI failure.

The follow-up routes `__tests__/api/cloud/git-service.test.ts` and `__tests__/components/features/skills/extensions-mobile-hub.test.tsx` to ordinary forks, matching the existing Cloud settings suite, so SDK fetch calls and MSW interception use the same global realm. Assertions, handlers, timeouts and production behavior remain unchanged. The actual before/after full-CI results are assessed separately; the local green run alone does not establish a definitive upstream root cause.

On the follow-up head, the Cloud suites plus lint guards pass: **314 tests across 27 files**, with the original 171 guard cases included. See [isolation-tests.log](isolation-tests.log). New full CI runs on the follow-up SHA; no further blind rerun was sent for the failed original run.

## Final current-head result

On `553efeb0a6ed07ac57769bcca0b1bfbe72484447`, [Ubuntu CI](https://github.com/OpenHands/OpenHands/actions/runs/49257582293/job/151543123579) passes **931 files / 12,424 tests**, with three skipped and seven todo. Lint, app/library builds and package verification pass. Registered product checks and effective required checks are green, including Windows and both Docker architectures. Existing approval remains in place.

The full local Mac run passes 929 files / 12,409 tests; its sole failing file is the Docker automation KV-secret fixture (13 assertions). The same fixture fails on unchanged main because the local Bash startup sources a missing `/.local/bin/env` and emits stderr. This local-environment issue does not occur in the green complete Linux run. The two Cloud suites pass in the complete local and CI runs after isolation. No assertions, timeout limits or required checks were weakened.
