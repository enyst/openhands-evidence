# Ingress 502 after an Agent Server 500 (2026-12-16)

Found during the verify-openhands daily map pass at main@20ea01a, with Agent Server 1.71.1 and automation 1.41.1.

- `ui-refused-save-502.png`: F10.edit with an LLM profile whose `max_input_tokens` is 16000. Validate answers 500, and the save right after it gets a 502 from the ingress. The newest toast says `An error occurred`; the older toasts show the server's reason.
- `net-10.json`: the browser's network record for that attempt (`browser network --filter /api/profiles`): validate 500, then the save 502 3 ms later.
- `pair502.mjs`: a minimal repro that sends validate and then save on one keep-alive connection. Usage: `node pair502.mjs <baseUrl> <sessionKeyFile> 200 0`.
- `ingress-1711-d0.json` (through the ingress, 1.71.1): 200 of 200 saves got 502 `Bad Gateway: read ECONNRESET`. `direct-1711-d0.json` (straight to the Agent Server): 200 of 200 got ECONNRESET. `ingress-1700-d0.json`: Agent Server 1.70.0 fails the same way.
- `mini-ingress.mjs`: a standalone httpxy proxy. With httpxy's default keep-alive agent, 100 of 100 saves got 502. With `agent: false`, 100 of 100 got the 500 and its reason.
