# Event-picker measured menu height — real Canvas

Upstream https://github.com/OpenHands/OpenHands/pull/20895. Recorded2026-12-18, AI-generated verification report on Engel Nyst's behalf. Baseline7eb3c2b833966dd0c5032196379f40b03c039b49; headb819d8584b16c22bac5c773ce1ff04412aec4d35. SDK/AgentServer1.73.1, real isolated Canvas/Chrome with telemetry declined. No modelcalls, API/event/DOM/style fabrication, saved drafts, created/scheduled automations or webhook deliveries.

## Reproduce
Launch each checkout with its own control-openhands, doctor/onboard skip analytics off. Open /automations/setup and choose Event in Trigger. Click Browse events; inspect ul[aria-label=Events], then resize the real viewport with the menu open. Arrange documented Paper or OpenHands-Neutral theme preference and repeat. Escape closes and Browse events reopens without saving the form. Screenshots are actual Trigger group crops.

Computed max-height matches baseline/head: desktop1440x1000=288px, phone390x844=225px, shortphone390x480=120px floor, shortdesktop1440x600=282px. Menu geometry also matches. Before literal inline maxHeight becomes the measured local CSS property in head; actual compiled max-height resolves to the same pixels.

Live local integration catalog supplies only All events, so the real list is60px tall: long-option-list scroll containment is not claimed from these images. Focused component/compiledCSS cases separately cover the measurement bridge,120floor/288cap,resize,scroll,close and reopen, handlers, and ordinary CSS emission. At shortphone the existing anchor can remain below the viewport; this parity capture does not claim a responsive-layout fix. No response or option list was fabricated to hide those limits.

105focused cases plus9 shippedCSS/build contracts, full lint, app build and library build pass on synchronizedhead. Independent code-only reviewer approved exactb819head. CurrentCI/bot remain merge gates.

## Clear phone follow-up
Image inspection found the initial helpdock obscured the field; those screenshots were excluded from publication (originals retained privately). Real form scrolling250px places the trigger at y317 and menu y357 above the helpdock. All four fresh phone captures show it clearly, with max-height288px and4pxgap; baseline/head and before/after screenshot metrics match. No dock was hidden or DOM altered. Short480px images remain excluded; original viewport-only numerical measurements remain reported with their limits.
