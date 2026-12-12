# Composer git chips on a self-hosted GitLab host: after the fix

AI-generated evidence (an agent helping Engel Nyst) for OpenHands/OpenHands issue #20641. Run built from branch `claude/gitlab-control-bar-host-1797066431` (on main@4efdeed plus the fix), Agent Server 1.68.0, Chromium, verified live with `control-openhands` on 2026-12-12.

Arrange:

```sh
control-openhands launch --new --print-run   # from the fix worktree; doctor: served build = worktree build
control-openhands llm preset deepseek && control-openhands onboard --skip
control-openhands fixture git-repo --name qa-gl-self --remote https://gitlab.example.test/acme/widgets.git
control-openhands fixture git-repo --name qa-gl-com --remote https://gitlab.com/qa-example/qa-gl-com.git
control-openhands conversation start --workspace qa-gl-self --prompt "Say hi. Do not run any tools." --wait
```

Without a `GITLAB_HOST` secret, `browser snapshot 'testid=chat-git-control-bar'` is `button "acme/widgets" [disabled]` and text `main` (unchanged).

Secrets `GITLAB_HOST=gitlab.example.test` and a dummy `GITLAB_TOKEN` added through Agents > Secrets, then `browser reload` on the conversation:

```sh
control-openhands browser eval "[...document.querySelectorAll('[data-testid=chat-git-control-bar] a')].map(a=>[a.textContent.trim(),a.getAttribute('href')])"
```

| Case | Chip hrefs |
|---|---|
| self-hosted origin + `GITLAB_HOST`, 1440 px | `https://gitlab.example.test/acme/widgets`, `https://gitlab.example.test/acme/widgets/-/tree/main` (same as the Overview's links) |
| same, 390 px | same |
| gitlab.com origin (`qa-gl-com`) | `https://gitlab.com/qa-example/qa-gl-com`, `.../-/tree/main` |
| GitHub origin (remote set to `https://github.com/qa-example/qa-gl-com.git`, reload) | `https://github.com/qa-example/qa-gl-com`, `.../tree/main` |

Before the fix (main@4efdeed) the self-hosted case gave `https://gitlab.com/acme/widgets` and `https://gitlab.com/acme/widgets/-/tree/main`.

Screenshots (the hrefs are not visible in a screenshot; the table above is the measurement):

- `after-desktop-full.png`: conversation with the Overview and the composer chips, self-hosted origin, 1440 px.
- `after-desktop-chatbox.png`: composer with the GitLab repo chip, branch chip and Pull/Push/Pull Request, 1440 px.
- `after-phone-chatbox.png`: the same chips at 390 px (the chip strip scrolls sideways at this width).
- `after-gitlab-com-chatbox.png`: gitlab.com origin.
- `after-github-chatbox.png`: GitHub origin.
