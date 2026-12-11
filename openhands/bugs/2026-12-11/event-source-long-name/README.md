# Long event source name with no spaces overflows its card and the Delete dialog (2026-12-11)

OpenHands/OpenHands main@b3627e0, local Agent Canvas run driven with `control-openhands`, Paper theme. Name `QA-long-` + 247×`W` (255 characters).

- `card-desktop.png`: the name runs past the card; `main` scrollWidth 4137 vs clientWidth 790.
- `card-phone.png`: 390 px, `main` 4153 vs 380.
- `delete-dialog-phone.png`: Delete confirmation message runs out of the dialog (paragraph 3499 vs 301), 390 px.

Not a regression of the 2026-12-10..11 range: the card markup and the Add form's 500-character name limit already existed at main@4d99a94. AI-generated on behalf of Engel Nyst.
