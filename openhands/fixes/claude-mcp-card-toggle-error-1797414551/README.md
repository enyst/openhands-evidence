# Fix for #20786: the agent editor's MCP card toggle shows its failures

The fix is on branch `claude/mcp-card-toggle-error-1797414551` (OpenHands/OpenHands), based on main@20ea01a. It was tested live with verify-openhands on a stack built from the fix, with Agent Server 1.71.1.

- `before-stale-toggle-desktop.png` (main): toggling a server removed behind the loaded card gets a 404 and no toast.
- `after-stale-toggle-desktop.png`, `after-stale-toggle-phone.png`: the same steps with the fix. One `PATCH /api/settings/mcp/qa_toasts` 404 and exactly one toast, `MCP server 'qa_toasts' was not found`.
- `after-backend-down.png`: with the Agent Server stopped, the toggle shows one `An error occurred`.
- Control: a healthy toggle sends `PATCH` 200, shows no error toast, and stores `enabled: false`.
