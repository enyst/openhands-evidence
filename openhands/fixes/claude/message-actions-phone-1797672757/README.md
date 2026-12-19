# Fix evidence: chat message hover actions at phone width (OpenHands/OpenHands#20926)

Branch `claude/message-actions-phone-1797672757` of OpenHands/OpenHands, on main@4e5ed2c. Captured 2026-12-19 by an AI agent helping Engel Nyst (@enyst), on a local `control-openhands launch --new` stack (Agent Server 1.73.1, automation 2.1.0, deepseek-flash, Paper theme).

- `before-390-agent.png`: main@4e5ed2c at 390 px; Copy to clipboard is cut off at the right edge (button x 359–384, scroll container ends at 374).
- `after-390-agent.png`, `after-390-user.png`: fix build at 390 px; Copy ends at x 374, the container's edge, on an agent message and a user bubble. `scrollWidth` = `clientWidth` = 358; `elementFromPoint` hits the button at x 352–372; clicking Copy puts the reply in the clipboard.
- `after-1440-agent.png`: fix build at desktop width; the action bar keeps its position (x 1223, as on main). At 767 px it ends at the container edge (751); at 768 px it is unchanged (x 721).
