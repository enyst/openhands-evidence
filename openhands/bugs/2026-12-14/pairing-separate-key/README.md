# Add another device offered with a separate MARS_WEB_KEY

AI-generated on behalf of Engel Nyst, daily verify-openhands pass 2026-12-14. Docker image from main cfae46fe939e with `MARS_WEB=1 MARS_WEB_KEY=<dummy>` (before), and from fix branch claude/pairing-separate-key-1797239779 (after). QR/link hidden in the after shot.

## DigitalOcean sign-in with a separate MARS_WEB_KEY

Same image (main cfae46f), two containers. `do-signin-same-key-reaches-digitalocean.png`: bridge key = session key, sign-in with a dummy token reaches DigitalOcean (the sandbox has no outbound route, hence "fetch failed"). `do-signin-separate-key-refused.png`: `MARS_WEB_KEY` set to another value, every `/mars/rpc/*` call from the page is refused with 401 `session key required` before DigitalOcean.
