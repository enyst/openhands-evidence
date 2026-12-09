# Project page padding (OpenHands Canvas)

Source: OpenHands/OpenHands branch `claude/project-thread-w5quiu`, commit
`5da5df950387e780e542ee9ae67f88fbd3cb1e9f`, on main `b20c037`. Date 2026-12-09.

Before: the Projects list and the project page sat flush against the app
sidebar on desktop widths below the page's max width. After: a 40px desktop
inset on both sides; phone layout unchanged.

How: `npm run dev:mock -- --port 5199`, Paper theme, Playwright at 1180x700,
1600x900 and 390x844, deviceScaleFactor 2. Mock data, no live backend (the
change is layout only).

AI-generated on Engel's behalf by Claude.
