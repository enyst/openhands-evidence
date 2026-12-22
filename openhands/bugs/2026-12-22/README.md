# Bug evidence, 2026-12-22

AI-generated on Engel Nyst's behalf during the daily verify-openhands map maintenance pass.
Source: OpenHands/OpenHands main@c83a461 (Agent Server 1.73.1, automation 2.2.0), local backend, Paper theme, 1440x1000 unless noted.

- `table-card-remove-overflow/`: factory Overview, Edit layout, table metric card at Small and Tall; the Remove (X) control sits 6 px past the card's right edge. Two independent runs.
- `edit-layout-hint-stale/`: Edit layout header still says other card options are not saved, after a card's Title/Footer ("Done runs" / Window total) was saved and reloaded.
