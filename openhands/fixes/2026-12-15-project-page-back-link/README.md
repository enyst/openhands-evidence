# Project page Back link only when the sidebar is hidden (OpenHands Canvas)

Source: OpenHands/OpenHands branch `claude/project-thread-w5quiu`, commit b330ec2eb30fb8fd56fb2b093179cba5410a6389, on main f5796b5. Date 2026-12-15.

Before: the project page showed "Back" above the title while the sidebar showed its own Back row (expanded) or Back chevron (collapsed rail). After: the page link shows only below md, where the sidebar is a closed drawer.

How: `npm run dev:mock -- --port 5199`, Paper theme, Playwright at 1180x700 (sidebar expanded, then collapsed) and 390x844, deviceScaleFactor 2. Mock data.

AI-generated on Engel's behalf by Claude.
