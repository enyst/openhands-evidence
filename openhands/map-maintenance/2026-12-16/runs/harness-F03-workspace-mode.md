# Verification ledger — run 2026-12-16T0941-a03475

Revision `899db5ffb2125a7e663ed731e271c4c8aacfeb81`, local mode, Agent Server 1.71.1, base http://127.0.0.1:18820.

Checks: 4 — pass 4, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F03 | 4 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F03.workspace-mode | control-openhands workspace open qa-repo --mode new_worktree (fixture git-repo qa-repo) | Mode picked in the composer Environment chip; CLI prints mode new_worktree and Home chip row reads qa-repo / Worktree; openhands-last-local-workspace-mode new_worktree → ok:true, mode new_worktree, label Worktree, preview 'qa-repo\nWorktree'; storage openhands-last-local-workspace-mode=new_worktree. Before the CLI fix the same command timed out after 30s waiting for testid=home-git-control-bar-preview (not rendered on Home) | pass | harness fix: openWorkspace reads home-composer-actions + workspace-mode-selector aria-label | `evidence/F03.workspace-mode/cli-open-worktree.png` |
| F03.workspace-mode | control-openhands workspace open qa-repo --mode local_repo | CLI prints mode local_repo; chip row reads qa-repo / Local → ok:true, mode local_repo, label Local, preview 'qa-repo\nLocal' | pass |  | `evidence/F03.workspace-mode/cli-open-local.png` |
| F03.workspace-mode | control-openhands conversation start --workspace qa-repo --mode new_worktree --prompt 'Reply with only the word ok. Do not run any tools.' --wait | Conversation starts in a worktree /tmp/conversation-worktrees/<id>/qa-repo on branch openhands/<id> → id 070330f3-2c39-4599-b409-04da7452d04b, status finished, workspace /tmp/conversation-worktrees/070330f3-.../qa-repo, git HEAD openhands/070330f3-2c39-4599-b409-04da7452d04b. Before the fix this command failed with the same home-git-control-bar-preview timeout | pass |  | `evidence/F03.workspace-mode/cli-start-worktree-chat.png` |
| F03.workspace-mode | control-openhands conversation start --workspace qa-repo --mode local_repo --prompt 'Reply with only the word ok. Do not run any tools.' --wait | Conversation runs directly in the fixture folder → id 3c9727b0-ddbc-4367-baaf-5cd42cbe7c48, status finished, workspace /tmp/claude-0/ohv/2026-12-16T0941-a03475/workspace/qa-repo | pass |  | `evidence/F03.workspace-mode/cli-start-local-chat.png` |
