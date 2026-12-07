# OpenHands/OpenHands#20407: Turn into project

PR: https://github.com/OpenHands/OpenHands/pull/20407 (issue #20406)

Screenshots of the running Canvas, taken 2026-12-06 with `control-openhands`
against the released Agent Server 1.66.0, Paper theme, `projects` flag on
(11 off). Source commit: e84b870 (single-click shape); 08 and 09 retaken after
the Ctrl+K "Open project" description fix in the same commit.

| File | State |
|---|---|
| 01-header-menu.png | Header ⋮ menu offers Turn into project |
| 02-sidebar-menu.png | Sidebar row ⋮ menu offers it |
| 03-command-menu.png | Ctrl+K offers it |
| 04-starting-toast.png | "Starting project…" while it starts |
| 05-landed-on-coordinator.png | Landed on the coordinator; its first message is the system note naming the conversation |
| 06-coordinator-menu-none.png | The coordinator (in a project) has no item |
| 07-header-menu-open-project.png | Header menu switches to Open project |
| 08-sidebar-menu-open-project.png | Sidebar row menu switches to Open project |
| 09-command-menu-open-project.png | Ctrl+K switches to Open project |
| 10-open-project-board.png | Open project lands on the project |
| 11-flag-off.png | Projects flag off: no item |

Not shown: the coordinator acting on the note (the test LLM was unavailable).
Later review fixes (8ad42ca: coordinator folder, reserved tag, fresh tag read)
are covered by unit tests, not new screenshots.

---

Written by Claude (AI agent) on behalf of Engel Nyst.
