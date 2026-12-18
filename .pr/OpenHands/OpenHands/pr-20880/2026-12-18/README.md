# Legacy color aliases — actual Canvas proof

Upstream https://github.com/OpenHands/OpenHands/pull/20880. Recorded 2026-12-18; AI verification report on Engel Nyst's behalf. Baseline `7eb3c2b833966dd0c5032196379f40b03c039b49`; head `a7db2d36b8e07ff18c0f1fcef255f60eb5ac6849`; both real Local Agent Server1.73.1.

Genuine QA conversation5f1f5803-212c-430f-87c6-fc02b7a4a8b5 was created by the existing authorized App Proxy DeepSeek Flash profile, bounded to its new private workspace: file editor created `before`, replaced with `after`, and returned a Markdown quote. A separate exact child-shell command `sh -c 'printf QA_terminal_output; exit 17'` produced real output/exit17. The earlier top-level exit killed its persistent shell and lost output; it is not the badge proof. No source, DOM, events, responses or metrics fabricated.

Both builds render that same backend through normal Add Backend. Use `control-openhands browser goto /conversations/<id>`, expand the generated edit and child-shell action groups, and inspect/screenshot their actual output. Arrange the documented theme preference `paper` or `openhands-neutral`, reload and repeat. Diff also captured at390x844; desktop1440x1000. Raw computed JSON preserves actual quote/exit/diff text and ink/surface. All measured baseline/head colors match exactly.

Existing rejected conversation75f604e4-6bf4-4cff-a4e4-b6f93650d884 supplies a real HIGH-risk Bash label; its deletion was rejected, never approved. The owned QA target remained intact. Manual device entry `/oauth/device/verify` supplies Continue, desktop/phone; no code was entered/submitted and no device authorized. Baseline and head inherit identical ink after dead `text-primary-foreground` removal.

**Pre-existing visual limitation:** the device Continue button's inherited ink has very poor contrast (Paper ink equals its background). It is reproduced on baseline and head; this alias cleanup preserves it rather than silently changing the palette. The same fixed tool palette remains pale on Paper. These captures prove parity, not contrast compliance. Device contrast should be corrected separately with an explicit foreground role.

144 focused policy/consumer tests, full lint, app build and library build pass. Independent source-only reviewer approved the exact head; current CI and bot approval remain merge gates. Cropped screenshots show affected actual UI; only QA paths/content, no credentials. No Notebook or release artifacts.
