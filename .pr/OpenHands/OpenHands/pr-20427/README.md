# name composer menu bounds and preserve measured placement

PR: https://github.com/OpenHands/OpenHands/pull/20427

All composer observations match. The overflow control remains hidden when actions fit at desktop and 390px. At 320×700 and 280×700, its actual menu keeps fixed positioning, z-index 9999, top 578px, left 68px, transform translateY(-46px) for the 46px menu, and an 8px trigger gap. The Model submenu retains -4px top offset, 60vh = 420px maximum height, and overflow-y:auto. The existing phone submenu off-screen issue (#18063) is visible on both revisions and is not claimed fixed. The ACP-only standalone model popover is covered by its existing component suite and compiled CSS, not a live ACP run. Each real DeepSeek V4.1 Flash App Proxy conversation replied READY with zero tool actions.

Before: `f21a48ed889767716a06bac8d69fcb9096a45be8`
Captured after: `5b98ac35af951e6c7ec83d65c77a4c0f253d575b`
Current PR head: `817ad326b1e12d11642dce6f1ae2840c9c90c27e`

Captured component source is byte-identical to the final head; shared CSS declarations/rules are equivalent after whitespace normalization. Intervening changes relocate guide/guard registrations, restore unrelated CSS formatting for the existing contrast parser. See index.html, measurements.json and verification.json. Download comparison.mp4 for labelled Before/After slides with quiet ambience.
