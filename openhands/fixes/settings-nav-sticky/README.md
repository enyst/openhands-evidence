# Fix: keep the desktop settings nav pinned on tall pages

Branch `claude/fix-settings-nav-sticky` (on main@930e9fe). Recipe: 1440x1000, `browser goto /settings/app`,
`browser hover 'testid=settings-page-subtitle'`, `browser scroll --by 1000`, `browser bbox 'testid=settings-navbar-desktop'`.

- `before-app-scrolled.png`: main, nav at y -360 (the app shell scrolled; main did not).
- `after-app-scrolled.png`: fix, nav at y 32; main scrolls (scrollHeight 1981, clientHeight 968).
- `after-phone-app.png`: fix at 390x844, /settings/app; main still scrolls (scrollTop 1000 after the wheel).

AI-generated on Engel Nyst's behalf.
