# Dropdown trigger contract — real Canvas proof

Upstream https://github.com/OpenHands/OpenHands/pull/20881. AI-generated verification report on Engel Nyst's behalf,2026-12-18. Baseline7eb3c2b833966dd0c5032196379f40b03c039b49, head4a0c03b60bdc1ac4f2051fc8bf7fe0e3d904ec67, SDK/AgentServer1.73.1 andautomation1.43.1.

Real isolated Canvas stacks via control-openhands, Google Chrome, npm11.12.1. Optional telemetry declined; no modelcalls/credentials/DOM or style injection/fake responses or events. Doctors passed before/after; only the two owned runs stopped, all owned ports closed.

## Reproduce
Launch each checkout with its own CLI `launch --new --sdk-version 1.73.1`,doctor,onboard skip analytics off. Through Settings > Application choose Paper or OpenHands-Neutral, return Home. Use desktop1440x1000 orphone390x844 (open mobile sidebar drawer before driving its visible trigger). Observe default, hover-open, select Connected Local, click-open and Escape-closed. Hover/click open the list, Local selection closes and retains Local, Escape closes. Normal setup uses no LLM profile; no backend switch/addition was tested.

All20 baseline/head pairs of computed observations are identical:235x40px trigger with15px systemfont, transparent1px border/8px radius/padding0 8px;279x134.265625px menu placed upward4px above trigger. Paper anddark ink/placeholder/background match; all8 revision/theme/viewport cases have0app/pageerrors. See JSON, and selected default/open PNGs. First headPaperphone setupEscape closed the drawer; that invalid attempt is excluded. Corrected phone sequence omits initialEscape and waits for drawer animation.

Default primitive variant is **not-run live**: backend-selector is the only natural production consumer and uses variant sidebar. Default component/contract tests are separate; no synthetic probe is presented as live UI. Cloud, embedding, nondefault hostrootfonts and otherbackend switches remain outside this bounded pass.
