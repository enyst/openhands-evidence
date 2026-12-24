# TS client: an abort during request setup is ignored on the Node GET-with-body path

Checkout: OpenHands/software-agent-sdk main@124beb3f214c2f249559138079352b855e1ee330.

- `repro.mjs`: standalone Node repro against a local HTTP server that answers `[null]` after 3 s (no agent server needed). It is run from a built copy of `clients/typescript`, imported as `./client/dist/index.js`.
- `out-node22.txt`, `out-node24.txt`: its output. Case (a) is `batchGetEvents(ids, {signal})` aborted synchronously right after the call. The call **resolves** `[null]` after about 3 s, and the server log shows the request was sent. Cases (b) and (c), aborted later, and (d), the fetch path, reject with the caller's reason.
- `map-run-F34.call-cancel-get-body-setup.json`: the feature-map recipe `F34.call-cancel-get-body-setup` replayed on a fresh agent server (`control-agent-server map run --file F34 --only F34.call-cancel-get-body-setup --fresh --record`). It fails at `jq -e '.get_with_body == {"rejected": "reason"}'`.
- `program-output.json`: the program the recipe runs. Its output is `{"fetch":{"rejected":"reason"},"get_with_body":{"resolved":[null]}}`.
