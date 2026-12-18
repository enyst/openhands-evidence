AI-generated validation on Engel Nyst’s behalf.

PR #20895 ordinary main merge at `cd720b37f95a2991dde4254da7a6d9650eef2ac4` imports `ad99093e04d9afd6bdaec07e70b363f9b39045cd`, including the missing organization Apps response fixture from #20903.

The previous Ubuntu failure was the desktop Apps navigation case, unrelated to event-picker production code. The fixture fix retains its original UI assertions and timeout and adds a guard against unhandled requests.

Focused regression tests, full lint, app build and library build pass. The event-picker source and its compiled Tailwind utilities are unchanged. Existing live screenshots remain pinned to their actual captured head; this is source/build continuity, not a new live capture. See continuity.json for exact scope and hashes. CI and independent source review remain separate gates.
