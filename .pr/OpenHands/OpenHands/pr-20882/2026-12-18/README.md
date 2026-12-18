# Heading typography contracts

Upstream https://github.com/OpenHands/OpenHands/pull/20882. Recorded2026-12-18. Baseline `7eb3c2b833966dd0c5032196379f40b03c039b49`, head `317d97d6a0fdc7da448310263f932d01aa6adec5`. AI-generated verification report on Engel Nyst’s behalf.

Real Canvas with real Local Agent Server1.73.1 on both builds. No model invocation is needed for these static UI paths. No DOM/events/styles were fabricated.

Launch each checkout with its own `control-openhands launch --new`, doctor/onboard skip, configure existing App Proxy profile privately to dismiss the unconfigured-model banner (no model call). Verify the backend selector has settled on Local before captures. Set the supported theme preference, reload, navigate to `/conversations` for Home or `/oauth/device/verify` for the actual device-code entry form. No device code was entered or submitted; no device was authorized.

Paper Home at1440x1000 and390x844, Paper device atdesktop, and OpenHands Neutral device atdesktop have identical baseline/head font-size,line-height,weight,family,alignment,color and tags. Home remains32px/48px, device remains24px/32px, weight500. The compact device line-height preserves the existing cn conflict behavior (the24px font size replaces the original leading-5). See computed-headings.json and paired PNGs.

54 focused policy/semantics/rendered stylesheet tests, full lint, app build and library build pass. Source-only independent reviewer approved the exact head; body Typography is a separate dependent batch, not claimed complete here.
