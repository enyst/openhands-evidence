# Fix for OpenHands/OpenHands#20733

Branch `claude/marketplace-custom-automation-1797330000`, commit 17d6baf, run through verify-openhands (`control-openhands launch --new`, `llm preset deepseek`, `onboard --skip`), Marketplace switch on.

- marketplace-automation-tab.png: server-backed Marketplace (All marketplaces), "Automation templates (28)". The agent-server's `/api/marketplaces/catalog` still returns 29 automation entries, including `custom-automation`; the UI no longer lists it.
- marketplace-search-custom.png: searching "custom" finds only Upstream fork sync (its description says "customizations"); no Custom automation card.
- set-up-github-pr-reviewer.png: Set up on GitHub code review lands on `/automations/templates?q=GitHub+code+review`, which lists the template.

Each of the 28 listed templates' Set up target (`/automations/templates?q=<title>`) was opened and none showed "No matching templates found". The same check on `?q=Custom+automation` does show it.

The Marketplace switch was turned back off before the run was stopped.
