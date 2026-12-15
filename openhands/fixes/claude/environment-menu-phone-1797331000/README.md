# Fix: Home Environment menu inside the viewport at phone width (OpenHands#20734)

Branch `claude/environment-menu-phone-1797331000`, run through `control-openhands` from the fix worktree (Agent Server 1.71.1, base main@66da9e9).

Steps: `launch --new`, `doctor`, `llm preset deepseek`, `onboard --skip`, `browser viewport phone`, `browser goto /`, `browser click 'testid=workspace-mode-selector'`, `browser bbox 'testid=workspace-mode-selector-menu'`.

| Case | Chip box | Menu box | insideViewport |
|---|---|---|---|
| 390x844, label chip (`Local`) | x 162.86, w 88.92 | x 126, w 256 (right 382) | true |
| 390x844, compact icon-only chip | x 162.86, w 48 | x 126, w 256 (right 382) | true |
| 1440x1000 desktop | x 632.86 | x 632.86, w 256 (left-aligned to chip, unchanged) | true |

Before (from the issue): menu x 162.86, right 418.86, insideViewport false.

- env-menu-phone-label.png
- env-menu-phone-icon-only.png
- env-menu-desktop.png
