# Agent editor MCP card: a failed enable/disable toggle shows no error (2026-12-16)

Found during the verify-openhands daily map pass at main@20ea01a (Agent Server 1.71.1), and reproduced again by an independent agent: 3 times with a stale server and 2 times with the backend down.

- `desktop-stale-toggle-no-toast.png`, `phone-stale-toggle-no-toast.png`: the server `qa_vc_toasts` was deleted through the API behind the loaded card. Clicking its toggle sends `PATCH /api/settings/mcp/qa_vc_toasts` → 404, no toast appears (`toasts --history` is `[]`) and the toggle stays enabled. The red X is the toggle's hover state.
- `backend-down-toggle-no-toast.png`: Agent Server stopped. Three `PATCH` requests → 502, and again no toast.
- `control-stale-delete-toast.png`: control. The same stale server's **Delete** in the same card shows `MCP server 'qa_vc_toasts' was not found` once.
