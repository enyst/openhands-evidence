# Managed-agent menu: named geometry

Upstream https://github.com/OpenHands/OpenHands/pull/20873. Recorded2026-12-18. Baseline `7eb3c2b833966dd0c5032196379f40b03c039b49`, head `c8a6ee278d5f64b450681c971909918837c30380`. AI-generated verification report on Engel Nyst’s behalf.

Actual production Canvas UI, real local Agent Server1.73.1, and the repository’s official DigitalOcean stand-in. This is NOT a live DigitalOcean account/API capture. The unmodified stand-in runs on loopback;14 task-owned QA agents were arranged using its documented config endpoint, giving15 menu rows with the existing standin-agent. No paid resources or actual DigitalOcean credentials were used.

Reproduce with each checkout’s `control-openhands launch --new --mars-web`, doctor and onboard skip; run the read-only verification skill’s `digitalocean-standin.mjs --run <owned baseline run> --seconds3600`, restart and reload. Point the owned head run’s MARS_API_BASE_URL at the same local stand-in, restart/doctor, and use Add Backend>Providers>DigitalOcean with the fixture placeholder token. Open the paused fixture session through the normal UI, dismiss its telemetry overlay, then open the agent menu.

Capture Paper desktop1440x1000 and phone390x844 (mobile drawer) with `browser screenshot`. Both builds have header width299px over panel289px (original calc(100% +0.625rem)), list max-height400px at1000px and337.6px at844px (40vh), overflow-y:auto, scrollHeight643px and15rows. Actual before/after geometry matches. Escape removes the menu in each case. Metrics are in computed-geometry.json.

109 focused policy/consumer tests,9 actual library-build tests and full lint passed. The added library contract verifies managed-agent-menu-height under the shipped Canvas scope. A fresh source/GitHub-only reviewer approved this exact head; real runtime/CI/bot gates are handled separately.
