# Fix: Escape on the tag popover closes only the popover (OpenHands#20735)

Branch `claude/tag-popover-escape-1797331001`, run through `control-openhands` from the fix worktree (served build matches checkout 010f107, Agent Server 1.71.1).

Steps: `launch --new`, `doctor`, `llm preset deepseek`, `onboard --skip`, `conversation start --prompt "Reply with only: pong. Do not run any tools." --wait`, `api PATCH /api/conversations/<id> --write` with 5 tags (row shows `+3` at phone width), `browser viewport phone`, `browser goto /`, click `sidebar-mobile-menu-toggle`, click `conversation-card-tag-overflow` (aria-expanded true, focus on it), `browser press Escape` twice.

| Step | sidebar-mobile-drawer | popover | aria-expanded | activeElement |
|---|---|---|---|---|
| Popover open in drawer | 1 | 1 | true | conversation-card-tag-overflow |
| After 1st Escape | 1 | 0 | false | conversation-card-tag-overflow |
| After 2nd Escape | 0 | - | - | - |

Repeated a second time on phone: same result. Desktop (1440x1000): popover opens, one Escape closes it (count 0), focus on `+3`. `browser errors`: 0 page errors, 0 app errors.

Before (from the issue): one Escape closed both popover and drawer (count 0) in 4 of 4 attempts.
