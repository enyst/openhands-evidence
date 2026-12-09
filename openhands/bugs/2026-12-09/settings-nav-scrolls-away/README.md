# Desktop settings nav scrolls out of view on /settings/app (2026-12-09)

Source: OpenHands/OpenHands main@930e9fe, local Agent Server 1.67.0, 1440x1000, control-openhands.
Found in the daily feature-map pass, reproduced independently on a fresh stack.

- `app-scrolled-nav-gone.png`: /settings/app after `browser scroll --by 1000`; the nav is at y -360.
- `runtime-scrolled-nav-pinned.png`: /settings/runtime (too short to scroll); the nav stays at y 32.

AI-generated on Engel Nyst's behalf.
