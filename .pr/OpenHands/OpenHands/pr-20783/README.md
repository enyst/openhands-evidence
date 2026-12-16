# Wait for Home profile-choice launch completion

[OpenHands/OpenHands#20783](https://github.com/OpenHands/OpenHands/pull/20783) · [Issue #20782](https://github.com/OpenHands/OpenHands/issues/20782) · 16 December 2026.

Source `100f45f309c501ad16a6b631be76427407f8201d`; base `20ea01a7c7a6468770f6035ee283cd558b3d164d`. npm 11.12.1, committed lock, Node 24.22.1, Vitest 5.1.2. The permanent change is seven lines in one existing test file. Product source, APIs, CSS, dependencies, mocks, timeouts and skipped cases are unchanged.

## Completion barrier

The preceding Cloud profile-choice cases previously ended after the create API spy was called. The mutation still awaits installed-plugin bookkeeping, then Home clears its global reasoning selection before publishing the final launch target. An earlier case’s late continuation can clear the next case’s newly seeded choice.

```diff
 submit profile choice
 assert create payload
+await observable final target
 end test
```

Both existing valid/deleted-profile rows now wait for the real launch store to contain `targetId: "conv-abc"`. Payload assertions and the subsequent reasoning-effort expectation remain intact. This is test lifecycle isolation, not a production reasoning-behavior fix.

## Controlled before and after

A temporary fixture replaces only the underlying installed-plugin response: it waits up to 500ms and releases older pending reads when the following case seeds medium. That makes the stale cleanup land during the following test rather than relying on machine speed.

- Before: two selected cases pass; the reasoning case fails with `expected undefined to be medium`. [Actual output](repro-before.log).
- After: the same fixture and three selected cases pass. [Actual output](repro-after.log).
- The 57 other cases are filtered out only for this targeted reproduction; no test is marked skipped by the repair.
- The temporary fixture is removed before the source commit. All 60 Home-launcher tests then pass with the ordinary fixtures. [Actual output](home-tests.log).
- Full lint/typecheck/query-return/oxlint/source-format checks pass with 24 existing warnings and zero errors. [Output](lint.log).

[The exact temporary fixture](reproduction.patch) is review-only evidence. To reproduce in an isolated worktree of either pinned revision, inspect and apply that zero-context patch with `git apply --unidiff-zero` to its existing Home test, generate i18n with `npm run make-i18n`, then select the three cases:

```sh
npx vitest run __tests__/components/features/home/home-chat-launcher.test.tsx --maxWorkers=1 -t 'forwards only a valid home LLM choice|forwards a home reasoning effort override'
```

Discard the temporary fixture afterwards. The source PR contains only the completion wait. [verification.json](verification.json) records exact source hashes and outcomes. Local worktree prefixes are normalized in logs.

## CI and limits

The same reasoning assertion failed on [earlier main](https://github.com/OpenHands/OpenHands/actions/runs/49679259137) and the initial full CI of #20779, #20780 and #20781. The later exact-base main run succeeds and the isolated original Home suite passes, consistent with the demonstrated order-sensitive race. One bounded retry was requested for each lint PR; this repair records the durable test change independently and leaves those lint heads untouched.

Full GitHub CI is checked separately on this head. The local controlled fixture is regression proof for a test-only repair; it is not a running-Canvas demonstration or a claim that every possible launch race is fixed. No new UI capture, model call, screenshot or video was created. All new PRs remain open.

AI-generated verification on Engel Nyst’s behalf.
