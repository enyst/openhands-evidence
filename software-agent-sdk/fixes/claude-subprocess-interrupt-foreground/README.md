# Fix for #7812: interrupt() does not reach the foreground command on the subprocess backend

Branch `claude/subprocess-interrupt-foreground` (commit b7e6e61) in OpenHands/software-agent-sdk. Reproduced on Linux (the issue reports macOS).

Program: `.agents/skills/verify-sdk/programs/S14/terminal_interrupt.py` (map bullet "`interrupt()` stops the running command", `S14.terminal-interrupt`). A scripted agent runs a worker that records SIGINT (writes `sigint`) or, if never signalled, writes `done` after 3 s; the program drives `arun()` and calls `conversation.interrupt()` once the worker is ready.

- `before-main-de083aa-tmux.json`: tmux passes on main (`worker_got_sigint` true, `worker_finished_anyway` false).
- `before-main-de083aa-subprocess.json`: subprocess on main: `worker_got_sigint` false, `worker_finished_anyway` true, `separate_process_group` true (worker and shell in different process groups).
- `after-fix-tmux.json`, `after-fix-subprocess.json`: with the fix both backends pass every check.
