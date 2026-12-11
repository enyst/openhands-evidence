# Fix: wrap long event source names in the card and the Delete dialog

Branch `claude/event-source-long-name-1796980109` of OpenHands/OpenHands (commit 12b2d80, on main@b3627e0), built and launched with `control-openhands`; source name `QA-long-` + 247×`W`.

- `after-card-desktop.png`: name wraps in its card; `main` scrollWidth/clientWidth 790/790.
- `after-card-phone.png`: 390 px, 380/380.
- `after-delete-dialog-phone.png`: Delete dialog message wraps (paragraph 301/301).

Before: ../../bugs/2026-12-11/event-source-long-name/. AI-generated on behalf of Engel Nyst.
