# Conversation navigation

https://github.com/OpenHands/OpenHands/pull/20660

AI-generated review evidence on Engel Nyst's behalf, captured 2026-12-12. Baseline `81aeb84a75e6fbbd3252f9eb9272ab4e445f958c`; current PR head `2076061bf631faf32ad742fc87446206f86f5085`; after capture `58221b4e74c029c8a642f8645d0f70e26df824c3`. See `verification.json` for measured results, source hashes and honest limits.

Reconstruct the after checkout:

```sh
git checkout --detach 81aeb84a75e6fbbd3252f9eb9272ab4e445f958c
git cherry-pick 8c0dbc05e76f459d77dcac5cc536bd0b45f5c897
git cherry-pick 2076061bf631faf32ad742fc87446206f86f5085
git cherry-pick 1b278e9e3e3a40eaa4ad41316fa7516acb3253dc
git cherry-pick fb4f4fa8a1b7b97740f0746951dd938ba4b31d07
```

Launch each checkout with its own `control-openhands launch --new`, configure the saved DeepSeek Flash App Proxy profile, arrange a disposable git workspace and create a real conversation. For Projects enable the feature in Settings > Experimental and create an idle project through Canvas. The public verification JSON records only harmless rendered fixture text and computed styles, not settings, credentials or raw event exports.

Focused tests and full lint/typecheck pass; the combined tree passes 253 tests/10 files with 31 warnings and zero errors, from 41 warnings on the audited main.
