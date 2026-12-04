# Fix evidence: Home pinned automations beyond the 20 newest (#20312)

AI-generated on behalf of Engel Nyst. Branch `claude/fix-home-pinned-automations-1796377751` (commit 6b056b5c4), base main@2c4f474, verified 2026-12-04 on an isolated `control-openhands launch --new` stack (Agent Server 1.66.0, automation 1.38.0).

- `before-main-pin-missing-21-desktop.png`: main@2c4f474, 21 enabled automations, oldest pinned: no Pinned automations grid.
- `fix-pin-shown-21-desktop.png`, `fix-pin-shown-21-phone.png`: this branch, same setup: the pinned card shows with its run stats.
