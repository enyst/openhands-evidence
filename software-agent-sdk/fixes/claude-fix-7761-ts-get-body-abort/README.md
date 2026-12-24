# Fix for #7761: an abort during GET-with-body request setup is ignored

Branch `claude/fix-7761-ts-get-body-abort`, commit 4bc241f, based on main@124beb3.

- `vitest-without-fix.txt` / `vitest-with-fix.txt`: `src/__tests__/transport-options.test.ts` with the two new tests. Without the fix both fail: an abort right after the call, and an abort while an async `apiKeyProvider` resolves. With the fix all 14 pass.
- `map-run-F34.call-cancel-get-body-setup-on-fix.json`: the feature-map recipe `F34.call-cancel-get-body-setup` (marked known bug #7761) replayed against this branch with `control-agent-server map run --file F34 --only F34.call-cancel-get-body-setup,F34.call-cancel --fresh --checkout <fix worktree>`. It reports **xpass**, meaning the correct behaviour was observed. On main it is xfail.
- `program-output-on-fix.json`: that program's output on the fix (cwd is the fix worktree): `{"fetch":{"rejected":"reason"},"get_with_body":{"rejected":"reason"}}`.
- `F34-typescript-client-01-per-call-cancel-and-timeout-f34-call-can.json`: `F34.call-cancel` (pre-aborted and in-flight aborts, the #5611 cases) still passes on the fix.
