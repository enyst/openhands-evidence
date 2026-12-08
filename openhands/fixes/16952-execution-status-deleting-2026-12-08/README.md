# Canvas crash on the `deleting` execution status (OpenHands #16952)

AI-generated evidence on Engel Nyst's behalf, 2026-12-08.

- Base: OpenHands `main` @ a6cd773 (Agent Canvas 1.50.0).
- Fix: branch `claude/project-thread-9gwmyy` @ 56db197.
- Setup: `VITE_MOCK_API=true npx react-router dev` (MSW mock mode), with the
  mock conversation "Repo Testing" (id 2) reporting `execution_status: "deleting"`.
  That one-line mock change was local and is not part of the PR.
- Opened `/conversations/2` at 1280x800 in headless Chromium.

| File | Result |
| --- | --- |
| `main-deleting-crash.png` | main: the whole app is replaced by "An error occurred / Unknown executionStatus: deleting" (thrown in `getStatusCode`). |
| `fix-deleting-status.png` | fix: the conversation renders and the composer status reads "Deleting". |

The agent server sets `deleting` on the conversation info it sends while a
conversation is being deleted (webhook payload; catalog records), and the
typescript-client's `ConversationExecutionStatus` includes it. Canvas's local
`ExecutionStatus` enum did not.
