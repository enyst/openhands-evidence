# Fix for #7811: a resumed task reports the previous turn's answer as its partial result

Branch `claude/task-resume-partial-result` (commit 86b5144) in OpenHands/software-agent-sdk.

Program: `.agents/skills/verify-sdk/programs/S11/task_resume_partial.py` (map bullet "A resumed task that stops at its iteration limit", `S11.task-errors`, `S11.task-resume`). `pager` (limit 1) finishes a first task with `ARCHIVE_ALPHA`; the parent resumes it with a new request, on which `pager` writes `page1` and stops at the limit; a fresh task gets the same request.

- `before-main-de083aa.json`: on main, `resumed.text` is `Agent reached maximum iterations limit (1).\nPartial result:\nARCHIVE_ALPHA`; two checks fail (`resumed_mentions_previous_answer`, `resumed_has_partial_section`).
- `after-fix.json`: with the fix, `resumed.text` is `Agent reached maximum iterations limit (1).`, like the fresh task; every check passes (exit 0).
