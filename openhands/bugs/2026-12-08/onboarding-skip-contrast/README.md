# Onboarding "Skip for now" and "Skip Getting Started checklist" unreadable on light themes

Found by the daily verify-openhands map maintenance pass on OpenHands/OpenHands main@af1a8ea (2026-12-08). A second stack reproduced it independently.

Both controls sit below the onboarding card on the modal's black 60% scrim and use the theme's `text-muted` colour. Contrast was measured against the scrim pixels:

- Paper, `paper-skip-desktop.png` and `paper-skip-phone.png`: Skip is rgb(97,84,72) on (95,91,83), 1.08:1.
- Paper, hello step (`/?previewOnboardingStep=3`), `paper-checklist-label.png`: the checklist label is 1.04:1, and only the checkbox shows.
- Light+, `light-plus-skip.png`: 1.18:1.
- Solarized Light, `solarized-light-skip.png`: 1.07:1.
- OpenHands-Neutral, `neutral-skip-control.png`: 6.82:1, readable.
- `paper-skip-repro1.png`: an element crop from the first reproduction.

These are AI-generated on Engel Nyst's behalf.
