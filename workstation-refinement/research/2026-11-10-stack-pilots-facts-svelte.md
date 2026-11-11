Read-only pass complete. Two notes first: `907-life-legacy` does not exist under ~/Projects (it is `907-life`, which I used; there is also `aksailingclub-legacy`, not in your six). `cairn-themes` has no package.json at its root.

## 1. LSP plugins
- Installed: `typescript-lsp@claude-plugins-official` 1.0.0, scope user, installed 2026-11-08 (`/var/home/glw907/.claude/plugins/installed_plugins.json:151-159`; dir `~/.claude/plugins/cache/claude-plugins-official/typescript-lsp/1.0.0`).
- Enabled: NOT in `enabledPlugins`. `/var/home/glw907/.dotfiles/claude/.claude/settings.json:365-370` lists only `frontend-design@claude-plugins-official`, `cloudflare@cloudflare`, `tui-design@tui-design-marketplace`, `standards@glw907-standards` (live ~/.claude/settings.json is the same, checked by diff of that block). Repo settings: only cairn-cms has `enabledPlugins` (`standards` only); no repo mentions lsp. So it is installed but not enabled anywhere. The tooling manifests (`tooling/`) do not mention it; `~/.claude/docs/claude-tooling.md:22` says plugins are recorded by `enabledPlugins` plus `extraKnownMarketplaces`.
- Binaries: `typescript-language-server` is at `/home/linuxbrew/.linuxbrew/bin/typescript-language-server` (on PATH, Homebrew). `svelteserver` is not on PATH (`which` found none) and is not in any `node_modules/.bin`. Only cairn-cms has `node_modules` (its `.bin` has `playwright`, `playwright-core`, `tsserver`); the other five repos have no `node_modules`. No repo package.json lists `svelte-language-server` (they carry `svelte-check` ^4 only, a CLI, not the LSP).
- How a plugin declares its server: the `lspServers` key in `.claude-plugin/plugin.json`. No `.lsp.json` exists anywhere (searched ~/.claude and ~/Projects/*). Quote of `~/.claude/plugins/cache/claude-plugins-official/typescript-lsp/1.0.0/.claude-plugin/plugin.json`:
```json
"lspServers": { "typescript": { "command": "typescript-language-server", "args": ["--stdio"],
  "extensionToLanguage": { ".ts": "typescript", ".tsx": "typescriptreact", ".js": "javascript", ".jsx": "javascriptreact", ".mts": "typescript", ".cts": "typescript", ".mjs": "javascript", ".cjs": "javascript" } } }
```
A svelte entry would be the same shape: `"svelte": {"command":"svelteserver","args":["--stdio"],"extensionToLanguage":{".svelte":"svelte"}}` (shape inferred from the quote; the `args` and the language id are not verified against svelte-language-server docs).
- Smallest change: add `"typescript-lsp@claude-plugins-official": true` to `enabledPlugins` in the tracked settings.json (then `claude-tooling-sync apply` regenerates the live copy). The Homebrew binary is already present. Files: `/var/home/glw907/.dotfiles/claude/.claude/settings.json` (and the doc line `~/.claude/docs/claude-tooling.md:149` lists plugins in prose). A Svelte server needs a new local plugin dir with its own `plugin.json` plus `npm i -g svelte-language-server` (a new tier-manifest record per CLAUDE.md); nothing exists yet.
- Complication: the typescript-lsp plugin's extensions exclude `.svelte`, so it does not cover Svelte files.

## 2. Per-project plugins
User-level enabled (settings.json:365-370): frontend-design, cloudflare, tui-design, standards.
- `cloudflare@cloudflare` 1.0.2: 18 skills (all with SKILL.md): agents-sdk, basin, cf-cli, cloudflare, cloudflare-email-service, cloudflare-one, cloudflare-one-migrations, durable-objects, k2, nextjs-on-cloudflare, sandbox-migrate-to-next, sandbox-next, sandbox-stable, turnstile-spin, web-perf, workers-best-practices, workers-profiling, wrangler. It also ships an MCP server (`.mcp.json`: `cloudflare` http `https://mcp.cloudflare.com/mcp`, surfacing as 4 `mcp__plugin_cloudflare_cloudflare__*` tools here) and `rules/workers.mdc`.
- `tui-design@tui-design-marketplace` 1.8.1: 1 skill, `tui-design` (description 548 chars).
- Listing cost: the 18 cloudflare + 1 tui-design `description:` lines total about 4,200 characters (cloudflare ~3,650; per-skill 98 to 420).
- Useful where: tui-design only matters for Go/TUI repos (poplar, dubplate etc.), none of the six. cloudflare applies to repos with a wrangler config: cairn-pub (`wrangler.jsonc`), ecxc-ski, 907-life, aksailingclub-org (`wrangler.toml`), cairn-cms (`wrangler.test.jsonc` only); cairn-themes has none.
- Per-repo `.claude/settings.json`:

| repo | settings.json | enabledPlugins |
|---|---|---|
| cairn-cms | yes | yes: `standards@glw907-standards` only (plus `extraKnownMarketplaces`) |
| cairn-themes | yes (permissions only) | no |
| cairn-pub | yes, content `{}` | no |
| ecxc-ski | yes (plus `settings.local.json` with `enabledMcpjsonServers: ["svelte"]`) | no |
| 907-life | not found (.claude has hookify files, instructions, rules) | n/a |
| aksailingclub-org | not found (.claude has project-tracking.json, skills, worktrees) | n/a |

- Complication: `installed_plugins.json` also holds project-scope entries for poplar (code-review, frontend-design, superpowers, code-simplifier, skill-creator); no project scope for the six repos. Smallest change: move `cloudflare@cloudflare` and `tui-design@tui-design-marketplace` to project settings. tui-design would go in poplar and dubplate `.claude/settings.json`; cloudflare would go in the four wrangler site repos' `.claude/settings.json` (two of which do not exist yet). Remove both from `~/.dotfiles/claude/.claude/settings.json:365-370` and run `claude-tooling-sync apply`. The tui-design plugin's `.in_use` dir shows 9 live PIDs, so sessions are running now.

## 3. Playwright
- Declared in three places, two of them disagreeing:
  - Tooling manifest `/var/home/glw907/.dotfiles/claude/.claude/tooling/mcp-servers.json`: `playwright` stdio, `npx -y @playwright/mcp@latest --executable-path /usr/bin/chromium-browser` (unpinned).
  - Live `/var/home/glw907/.claude.json:3880-3888` (user-scope mcpServers): `npx -y @playwright/mcp@latest`, with NO `--executable-path`. This is drift from the manifest, which expects the flag. `~/.claude.json` is not a tracked file.
  - No `.mcp.json` or settings entry for playwright in any of the six repos (grep of repo `.claude/settings*.json`, and the only `.mcp.json` is ecxc-ski's).
- Duplicate `svelte` server (not playwright): user-level in the manifest and `~/.claude.json:3876-3879`, and again in `/var/home/glw907/Projects/ecxc-ski/.mcp.json` (enabled via `ecxc-ski/.claude/settings.local.json`). cairn-cms has a project entry in `~/.claude.json` (about line 2143) for `daisyui-blueprint` (`daisyui-blueprint-mcp`), unrelated.
- Playwright CLI and pins:

| repo | package.json pin | `node_modules/.bin/playwright` |
|---|---|---|
| cairn-cms | `playwright` ^1.65.0 (line 275); `examples/showcase/package.json` `@playwright/test` ^1.65.0 | present; installed 1.65.0 |
| aksailingclub-org | `@playwright/test` ^1.61.1 (line 30) | no node_modules |
| ecxc-ski, 907-life, cairn-pub | no playwright dep | no node_modules |
| cairn-themes | no package.json | none |

- `playwright` is not on PATH globally. Smallest change: pin the version in `mcp-servers.json` (and re-run `claude-tooling-sync apply` so the live entry regains the `--executable-path`). Files: `tooling/mcp-servers.json` and `~/.claude.json` (via apply). Complication: aksailingclub-org (^1.61.1) and cairn-cms (^1.65.0) differ; @playwright/mcp@latest has its own bundled playwright.

## 4. docs-fact-checker
- Agent file: `/var/home/glw907/Projects/cairn-cms/.claude/agents/docs-fact-checker.md` (82 lines). Frontmatter:
```
name: docs-fact-checker
description: Checks the changed lines of cairn-cms editor and admin docs pages (docs/editors/, docs/admin/) against the code at a commit and returns JSON findings. ...
tools: Read, Grep, Glob, Bash
model: claude-opus-5-5
effort: medium
```
- Eval set: `/var/home/glw907/Projects/cairn-cms/.claude/skills/cairn-writing-docs/evals/` (the only `evals` dir in cairn-cms, excluding worktrees). It evaluates the whole docs process (skill, this agent, docs path rules, CLAUDE.md), per `evals/README.md`. Files: `evals.json` (12 cases: 11 regression, 1 capability), `evals-site.json`, `run.mjs` (1351 lines), `run.test.mjs`, `setups/editor-deficiency.mjs`, `site-cases/` (14 JSON files), `history.md`, `sources.md`, `cycle-prompt.txt`. Rules: `.claude/rules/evals-docs-process.md` (path-scoped to the agent file) and `.claude/rules/docs-with-code.md`.
- How run: `node .claude/skills/cairn-writing-docs/evals/run.mjs <ref> [<ref>] [--suite regression|capability|all] [--case <id>] [--trials n] [--max] [--keep] [--control]` as a background command (README says it takes far longer than ten minutes). It builds fixtures under `~/.cache/cairn-docs-evals/fixtures/`, drives real sessions, and writes results to `~/.local/state/cairn-docs-evals/<run>/`. Two refs give an A/B over identical fixtures; a run over 120 sessions needs `--max`. `OVERLAY_FILES` (run.mjs:220) names the agent file and `CLAUDE.md`.
- What is scored: deterministic `checks` (types: contains, absent, changed, unchanged, bash, agent, skillNotCalled, verdicts), plus blind LLM `judge` assertions (`judgeTrial`, run.mjs:1040; `unknown` or failure counts as not passed). The agent-specific parts: the case `editor-history-limit` (evals.json ~lines 241-300) requires an `agent` check for `docs-fact-checker` and a bash `check:docs-gate`; `implicitDocsChecks` (run.mjs:643-653) adds both to any case that edits `docs/`. A `verdicts` check type with `gradeVerdicts` (run.mjs:563) grades the agent's JSON reply against a claim key (found false claims, at most 1 false positive); the one `verdicts` check type is wired in `runCheck` (run.mjs:632), but I found no case in `evals.json` using it (the count of `"type"` entries shows no `verdicts`). Reported rates are pass counts and pass^k per cell.
- Note: the global settings allow `claude plugin eval plugins/standards *` (settings.json:40), a different eval path, for the standards plugin.
- Smallest change: not specified by the row; cairn-cms is `main`, clean.

## 5. Cleanup
Hookify files (`hookify.*.local.md`, in `<repo>/.claude/`):
- ecxc-ski: 12 files (content-review-reminder, daisyui-v5-classes, daisyui-v5-vars, hardcoded-oklch, html-injection, no-arbitrary-tailwind, oklch-colors, site-constants, svelte5-runes, svelte-check-reminder, sveltekit-patterns, tailwind-v3-compat); all tracked in git, last touched 2026-05-27 (`39fa9fc`).
- 907-life: 11 files (same set minus content-review-reminder); tracked, last touched 2026-05-27 (`bb4b446`).
- cairn-cms, cairn-themes, cairn-pub, aksailingclub-org: none.
- Does anything read them? No. Hookify is not installed: no `hookify` in `installed_plugins.json` or `cache/claude-plugins-official` (cache holds code-review, code-simplifier, frontend-design, skill-creator, superpowers, typescript-lsp); it exists only as a marketplace listing (`marketplaces/claude-plugins-official/plugins/hookify`). No settings hook references hookify (grep of settings.json, dotfiles/claude, ~/.claude/docs: none; no `~/.claude/hookify*`). Other mentions in the repos are only historical specs and plans under ecxc-ski `docs/`.
- Smallest change: `git rm` the 12 and 11 files. Files: `/var/home/glw907/Projects/ecxc-ski/.claude/hookify.*.local.md` and `/var/home/glw907/Projects/907-life/.claude/hookify.*.local.md`.

Node declarations (workstation default is mise node `lts` = v26.13.0 per `mise ls --current` and `node -v`):

| repo | .nvmrc / .node-version / mise / .tool-versions | package.json engines | workflow node-version |
|---|---|---|---|
| cairn-cms | none | `>=24` | 24 (15 occurrences across 9 workflow files) |
| cairn-themes | none (no package.json; no node workflows found) | none | none |
| cairn-pub | none | none | '24' (deploy.yml:17) |
| ecxc-ski | `.nvmrc` = 24 | `>=22` | '24' (deploy.yml:18) |
| 907-life | none | none | '24' (deploy.yml:17) |
| aksailingclub-org | none | `>=24` | '24' (deploy.yml:17), 24 (ci.yml:29) |

Mismatches: ecxc-ski `engines >=22` against `.nvmrc` 24; cairn-pub and 907-life declare no engines; local node 26.13.0 is ahead of the CI/engines 24 everywhere.

## 6. CLAUDE.md sizes
Top level of every `~/Projects/*/CLAUDE.md` (bytes, lines): dubplate 13705/206, aksailingclub-org 12869/200, aksailingclub-legacy 10302/173, 907-life 8090/142, cairn-cms 7589/116, phonebook 7392/120, ecxc-ski 4851/102, cairn-themes 4186/80, poplar 3469/91, fishwright 3045/59. cairn-pub has no CLAUDE.md. Nested (the six repos): `cairn-cms/claude/CLAUDE.md` 3375/57, `cairn-cms/templates/waymark/CLAUDE.md` 1021/22, `cairn-cms/templates/waymark/.claude/cairn/CLAUDE.md` 3375/57. None is over 8,000.

Over 8,000 bytes, largest first, with largest sections by line count (counted from `#`..`###` headings, fences skipped; the line count includes the heading):
- `/var/home/glw907/Projects/dubplate/CLAUDE.md` (13705, not one of the six): Stack rules (mandatory skills by area) 59; the top `# dubplate` block 57; Facts agents get wrong 25; Safety rails 15.
- `/var/home/glw907/Projects/aksailingclub-org/CLAUDE.md` (12869, 200 lines): Deploy story 19; Build & Dev 19; Documentation 17; "One-check and visual-fidelity, for any design change" 16.
- `/var/home/glw907/Projects/aksailingclub-legacy/CLAUDE.md` (10302, not one of the six): Quick Reference 25; Rules (`.claude/rules/`) 17; Deployment 16; Secrets 11.
- `/var/home/glw907/Projects/907-life/CLAUDE.md` (8090, 142 lines): Code Quality Rules 25; cairn-cms admin 23; New Post 17; Development Workflow 15.

Smallest change: edit those files only; no file in the six repos besides aksailingclub-org and 907-life is over the line.

## Repo state

| repo | porcelain lines | branch | worktrees |
|---|---|---|---|
| cairn-cms | 0 | main | main plus about 95 others: `/tmp/rv456` (detached), about 75 `.claude/worktrees/agent-*` (one locked), `docs-2b-close-handoff`, 9 `docs-eval-nm-*` (detached), `docs-final-5`, `docs-final-capture`, `reviewed-pages`, `setup-tooling-r12` (locked, branch `setup-tooling-r17`) |
| cairn-themes | 0 | main | `/var/home/glw907/Projects/cairn-themes-wt/agent-first-1`, `.claude/worktrees/docs-layout`, `repo-organization` (locked), `survey-pass-2` |
| cairn-pub | 0 | main | `.claude/worktrees/docs-layout` |
| ecxc-ski | 0 | main | `.claude/worktrees/docs-layout`, `repo-organization` |
| 907-life | 0 | main | `.claude/worktrees/ch-c-contact` (`pass-c-contact`), `docs-layout`, `repo-organization` |
| aksailingclub-org | 0 | main | `.claude/worktrees/ch-c-org` (`asc-org-pass-c-pointers`), `docs-layout`, `repo-organization` (locked) |

In flight: cairn-cms worktrees are the dense area; `ch-c-contact` and `ch-c-org` look like a pass-C pair across 907-life and aksailingclub-org; `docs-layout` exists in all five site and theme repos.