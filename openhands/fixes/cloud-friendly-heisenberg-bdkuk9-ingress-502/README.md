# Fix for #20784: ingress 502 after an Agent Server 500

The fix is on branch `cloud/friendly-heisenberg-bdkuk9` (OpenHands/OpenHands), based on main@20ea01a. It was tested on Agent Server 1.71.1, with the stack launched from the fix worktree.

- `before-ingress-pairs.json` / `after-ingress-pairs.json`: `pair502.mjs` (see `openhands/bugs/2026-12-16/ingress-502-after-500/`), 200 validate→save pairs through the ingress. Before the fix: `500->502` 200 of 200. After: `500->500` 200 of 200, and the 500 now carries `Connection: close`.
- `before-refused-save-502.png`: main. The newest toast is `An error occurred`, because the save got a 502.
- `after-refused-save-reason.png`: the fix. 15 of 15 Save clicks in the LLM profile editor got `500>500` and toasted the server's context-window reason.
