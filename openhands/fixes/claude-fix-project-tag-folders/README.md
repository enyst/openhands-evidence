# fix: project tag folders (OpenHands/OpenHands#20686)

After-fix screenshots from a live local stack (`control-openhands launch --new`,
Agent Server 1.69.0, LLM profile deepseek-flash) built from branch
`claude/fix-project-tag-folders` (commit acf86dc). Projects turned on in
Settings › Experimental, project "QA Fix Tag" created from the sidebar
(coordinator tagged `project=2d8465e146244ff882a96a4ff71d3349`).

- `by-tag-folder-after.png`: View › By tag. The folder reads
  `Project: QA Fix Tag` (testid `thread-folder-drag-tag-project-2d8465e1…`),
  matching the card chip.
- `filter-by-tags-after.png`: View › Filter by tags lists the facet as
  `Project: QA Fix Tag`.
- `active-filter-chip-after.png`: the facet selected; the active-filter chip
  reads `Project: QA Fix Tag`, the stored selection stays
  `project=2d8465e146244ff882a96a4ff71d3349` and the list keeps the coordinator.
- `projects-off-folders-after.png`: Projects turned off. No project folder;
  the coordinator falls into `No tag` and shows no project chip.
- `projects-off-filter-after.png`: Projects off, View › Filter by tags shows
  `No tags yet` (no project facet).
