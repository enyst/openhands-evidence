# Fix for OpenHands/OpenHands#20732: setup form reachable above the help card at phone width

Branch `cloud/friendly-heisenberg-ayue7c`, live stack from the verify-openhands harness, 2026-12-15.

Measured after scrolling the form to its end (`document.elementFromPoint` at each control's centre):

| View | Card (y, height) | Form bottom padding | Result |
|---|---|---|---|
| Phone 390x844, `/automations/setup`, no timeout | 666, 158 | 208px | Name and Add Timeout hit themselves |
| Phone, timeout added | 666, 158 | 208px | Timeout seconds and Name hit themselves |
| Phone, `/automations/new/news-digest` | 666, 158 | 208px | no setup control hit by the card |
| Desktop 1440x1000, `/automations/setup` | 890, 90 | 208px | unchanged from before (card 90px) |
| Phone, card body text tripled (stress) | 238 tall | 278px | padding follows the card |

Card body text column at phone: 262px wide (was about 70px).
Before screenshots: see the issue (openhands/bugs/2026-12-15/setup-help-card-phone/).
