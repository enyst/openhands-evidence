# style automation portal menus through classes

PR: https://github.com/OpenHands/OpenHands/pull/20425

All twelve menu observations match across Add Automation, view selection, the dashboard kebab and the Home pinned menu at 1440×1000, 390×844 and 390×500. This includes fixed positioning, distinct z-indexes 9999/100000, menu dimensions, anchor offsets and upward flipping at short heights. Real grid/list switches, Escape dismissal and Home keyboard navigation are recorded. Initial focus targets match after normalizing independent fixture UUIDs. The isolated fixture has a yearly January 1 schedule and is temporarily enabled so Home lists it; no automation is dispatched and the stack is stopped before its next scheduled date.

Before: `f21a48ed889767716a06bac8d69fcb9096a45be8`
Captured after: `95b9ffc1305a04a1b15cf26501e2397683aee6a1`
Current PR head: `2fcfad131201cca39779d2817ef8e1fabf508fdb`

Captured appearance source is byte-identical to the final head; intervening changes only relocate guide/guard registrations. See index.html, measurements.json and verification.json. Download comparison.mp4 for labelled Before/After slides with quiet ambience.
