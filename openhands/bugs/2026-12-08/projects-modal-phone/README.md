# New/Edit project dialogs clipped at phone width

Found by the daily verify-openhands map maintenance pass on OpenHands/OpenHands main@af1a8ea (2026-12-08) and reproduced independently on a second fresh stack. Viewport 390x844, Paper theme, Agent Server 1.66.0.

- `new-project-phone-repro2.png`: `/projects?new=1`. `new-project-modal` is 520 px wide at x -65.
- `edit-project-phone-repro2.png`: the project page's Edit dialog, clipped the same way.
- `skills-modal-phone-control.png`: the Skills dialog, which uses the viewport cap, fits at the same width.

These are AI-generated on Engel Nyst's behalf.
