# Fix: cap the New and Edit project dialogs to the viewport height

Branch `claude/fix-new-project-dialog-height` of OpenHands/OpenHands (on main@930e9fe).
Same `control-openhands` recipe before and after: `browser viewport narrow` (320x700),
`browser goto '/projects?new=1'`, `browser bbox 'testid=new-project-modal'`.

- `before-320x700.png`: main, 754 px tall at y -27, clipped, no scroll.
- `after-320x700-top.png`: fix, 630 px tall at y 35, inside the viewport, content scrolls (scrollHeight 754).
- `after-320x700-scrolled.png`: after `browser scroll 'testid=new-project-modal' --by 400`, Create at y 605.
- `after-390x844.png`, `after-desktop.png`: unchanged at phone and desktop sizes.

AI-generated on Engel Nyst's behalf.
