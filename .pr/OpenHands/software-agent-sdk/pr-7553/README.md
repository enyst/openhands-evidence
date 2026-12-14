# SDK #7553 (decision cards graduation): verify-agent-server runs

AI-generated on Engel Nyst's behalf (Claude, 2026-12-14). Each file is the JSON
summary of `control-agent-server map run --file <F> [--only ...] --fresh --record --keep-going`
on branch claude/project-thread-6n7buy (904bd15 for F40, F39, F36; 1st F18 run there
found two stale indexes, fixed in the next commit; m-F18b.json is the re-run on it). DeepSeek flash.

- f40.json: F40 whole family: 9 pass, 1 xfail (F40.goal-abandoned-branch, known bug #6907).
- m-F18b.json: F18.experimental-features, -switch, -file-changes: pass.
- m-F39.json: F39.flag-gates: pass.
- m-F36.json: F36.restore and F36.runtime-env with their Requires chain: 8 pass (coordinator and worker have ask_user with no switch).
