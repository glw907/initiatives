**Row 1: gopls**
- Installed? No. `command -v gopls` returns nothing. `brew list --versions gopls` returns nothing. `~/go/bin` holds only `actionlint`. `brew info gopls` shows a homebrew/core formula exists ("Language server for the Go language").
- Plugin `gopls-lsp`: not installed and not enabled.
  - `~/.claude/plugins/installed_plugins.json` has no gopls entry.
  - `enabledPlugins` (`/var/home/glw907/.dotfiles/claude/.claude/settings.json:365-370`) lists only frontend-design@claude-plugins-official, cloudflare@cloudflare, tui-design@tui-design-marketplace, standards@glw907-standards (all true).
  - The plugin source is present in the marketplace checkout: `/var/home/glw907/.claude/plugins/marketplaces/claude-plugins-official/plugins/gopls-lsp`. The marketplace `claude-plugins-official` is known.
- The declaring file is `.../plugins/gopls-lsp/.claude-plugin/plugin.json` (version 1.0.0). There is no separate `.lsp.json`. The server declaration reads: `"lspServers": {"gopls": {"command": "gopls", "extensionToLanguage": {".go": "go"}}}`. It needs `gopls` on PATH.
- No gopls mention in `settings.json` or `claude/.claude/tooling/`.
- Brew manifest: `/var/home/glw907/.dotfiles/bluefin/Brewfile`. The Go block is at lines 51-54:
  - `# Go toolchain (brief: "Go via Homebrew")`
  - `brew "go"`
  - `brew "gofumpt"`
  - `brew "golangci-lint"`
- Line format is `brew "name"`, optionally followed by an inline `# comment`, e.g. `brew "googleworkspace-cli"   # gws: Google Docs/Drive/Sheets from Claude Code (2026-09-14)`.
- `bluefin-admin.md:50` says an install is recorded in the same session in the tier's manifest.
- Smallest change:
  - Add `brew "gopls"` to the Brewfile.
  - Add `"gopls-lsp@claude-plugins-official": true` to `enabledPlugins` in `settings.json`.
  - Run `brew install gopls` (not a file change).
- Files touched: `/var/home/glw907/.dotfiles/bluefin/Brewfile`, `/var/home/glw907/.dotfiles/claude/.claude/settings.json`.
- Complications:
  - The plugin is not in `installed_plugins.json`, so enabling it likely needs a `claude plugin install` run. I did not check how the other enabled plugins were installed.
  - Whether `claude-tooling-sync verify` expects a plugin manifest entry is unchecked. `tooling/` holds only `mcp-servers.json`, `retired-phrases.txt`, `vendored-skills.json`.
  - cairn-cms/tool's `.golangci.yml` and the Go `allowed-tools` frontmatter in the cobra skill already name gopls. This is only context.

**Row 2: house Go rules**
- `go-conventions/SKILL.md`: 2147 words, 14731 bytes, 377 lines.
- Sections, with lines per section (own text only, not subsections):

| Lines | Section |
|---|---|
| 9 | Go Conventions (title) |
| 15 | Principles |
| 39 | Anti-Patterns: Go That Looks Like Python or JavaScript |
| 9 | Modern Stdlib Idioms |
| 26 | Project Structure |
| 34 | CLI Framework |
| 23 | main.go |
| 35 | Error Handling |
| 14 | File Writes |
| 2 | Testing (own lines) |
| 9 | Unit Tests |
| 43 | Assertion Discipline (no useless tests) |
| 9 | End-to-End Tests |
| 6 | Golden Tests |
| 32 | Build System |
| 8 | Dependencies |
| 9 | Naming |
| 8 | Comments (own lines) |
| 24 | Comment-or-not (write-time gate) |
| 6 | Output |
| 5 | Module Naming |

- The skill has a `references/` dir with `comments.md`, `linting.md`, `modern-stdlib.md`.
- `~/.dotfiles/claude/.claude/rules/` exists and holds only `vale.md`. Its frontmatter:
```
---
paths:
  - "**/.vale.ini"
  - "**/styles/**"
---
```
- Files that tell a session to invoke `go-conventions`:
  - `/var/home/glw907/.dotfiles/claude/.claude/CLAUDE.md:77` ("Invoke `standards:go-conventions` before any Go code")
  - `/var/home/glw907/Projects/poplar/CLAUDE.md:42` ("`go-conventions`, mandatory for every Go file.")
  - `/var/home/glw907/Projects/dubplate/CLAUDE.md:90` ("invoke the `go-conventions` skill BEFORE")
  - `/var/home/glw907/Projects/cairn-cms/CLAUDE.md:40` (`tool/` is the Go tool; load `standards:go-conventions` for every file under it, plus `standards:golang-spf13-cobra`)
- `/var/home/glw907/Projects/sportsyou-notify/` has no `CLAUDE.md` ("not found").
- Other mentions, not instructions to invoke:
  - `.dotfiles/claude/.claude/docs/claude-tooling.md:141`
  - standards `agents/go-architecture-reader.md:32`
  - standards `skills/go-ship/SKILL.md:13`
  - the `evals/go-conventions-wrap-and-write` eval, which checks that the skill fired
- Smallest change to make it a rule: add `claude/.claude/rules/go.md` with `paths: ["**/*.go"]` and a one-line "invoke standards:go-conventions".
- Files touched: `/var/home/glw907/.dotfiles/claude/.claude/rules/go.md` (new). It may need a `stow -R claude`.
- Complication: the cobra skill already has `paths: "**/*.go"` frontmatter.

**Row 3: allow-serial-runners**

| Repo | Config | `version:` | `run.allow-*-runners` | golangci-lint version |
|---|---|---|---|---|
| poplar | `.golangci.yml` (43 lines) | "2" | not set (no `run:` block) | pinned 2.12.2 in `tools/go.mod:90`, built to `tools/bin/` by `Makefile:198-199` |
| cairn-cms/tool (`go.mod` at `tool/`) | `tool/.golangci.yml` (23 lines) | "2" | not set | pinned 2.15.0 in `tool/tools/go.mod:94` |
| dubplate | `.golangci.yml` (30 lines) | "2" | not set | none pinned. `Makefile:38` calls bare `golangci-lint`, so the brew one, 2.15.0 (`brew list --versions golangci-lint`). |
| sportsyou-notify | not found | n/a | n/a | not used (`Makefile:18`: `check: vet test`) |

- `allow-serial-runners` and `allow-parallel-runners` appear in no repo config and nowhere in the standards plugin docs (grep).
- `poplar/tools/go.mod` is a second Go module (the tools module).
- Smallest change: add `run:\n  allow-serial-runners: true` to each `.golangci.yml` (3 files).
- Complication: poplar's gate script says its newer workstation Go breaks the pinned v2.12.2, so it exports `GOTOOLCHAIN=go1.26.9` (`poplar/scripts/gate.sh`). The pin is old versus 2.15.0.
- Complication: dubplate's `.golangci.yml` is in the `check.sh:366` change-scope list. Not otherwise verified.

**Row 4: `--fresh` in gate scripts**
- `cairn-run-gate` (`/var/home/glw907/.dotfiles/bin/.local/bin/cairn-run-gate`):
  - Usage line 37-38: `cairn-run-gate [--fresh] '<gate string>' [log path]` and `cairn-run-gate --receipt '<gate string>'`.
  - Flag handling, lines 101-112:
```
fresh=0
usage="usage: cairn-run-gate [--fresh] '<gate string>' [log path] | --receipt '<gate string>' | --records <toplevel> <branch>"
    --receipt) mode=receipt; shift ;;
    --fresh) fresh=1; shift ;;
    --records) break ;;
    --*) echo "cairn-run-gate: unknown flag $1" >&2; ... exit 2 ;;
```
  - `--fresh`: a repeat call on an unchanged tree reprints the finished result ("reprinted from a finished run on this unchanged tree; re-issue with --fresh to rerun it", line 477). `--fresh` reruns the same tree (lines 13-14, 291-296). It never affects reattaching to a run still in flight.
  - `--receipt`: lookup only (lines 94-98, 231-251). It recomputes the tree fingerprint. On a match to a recorded exit 0 with a log ending "gate exit: 0" it prints `receipt: exit 0 (log: ...)` and exits 0. Otherwise it prints `receipt: none ...` and exits 1. It never starts a gate.

| Repo | Gate | How it calls the wrapper |
|---|---|---|
| poplar | `scripts/gate.sh` (CLAUDE.md:60) | `exec cairn-run-gate 'make check'` with `CAIRN_GATE_LANE=light`, `GOTOOLCHAIN=go1.26.9`. Rejects any argument: `if [ $# -ne 0 ]; then echo 'usage: scripts/gate.sh' >&2; exit 2`. |
| dubplate | `scripts/gate.sh` (CLAUDE.md:78) | `exec cairn-run-gate "bash scripts/check.sh${args:+ $args}"`. Allowed flags are `--scope-changed`, `--merge`, `--dry-run`, `--base <40-hex>`. Any other flag, including `--fresh`, hits the `*)` case and exits 2. Dry run uses the light lane. Otherwise the lane is unset (heavy). |
| cairn-cms/tool | No `scripts/gate.sh`. `Makefile` target `check` (`tool/Makefile:1`: "`make check` is the gate"). | Run as `CAIRN_GATE_LANE=light cairn-run-gate 'make -C tool check'`, the string that is allow-listed. |
| sportsyou-notify | `Makefile:18` `check: vet test`. No gate script, no wrapper, no CLAUDE.md. | none |

- Tracked `permissions.allow` entries (`settings.json:34-60`, 143 allow rules in total) that mention gate:
  - `Bash(bash scripts/gate/run-gate.sh *)`
  - `Bash(bash scripts/gate.sh)`
  - `Bash(bash scripts/gate.sh --fresh)`
  - `Bash(bash scripts/gate.sh --scope-changed)`
  - `Bash(cairn-run-gate --records *)`
  - `Bash(cairn-run-gate --receipt *)`
  - `Bash(CAIRN_GATE_LANE=light cairn-run-gate 'npm run check')`
  - `Bash(CAIRN_GATE_LANE=light cairn-run-gate 'make -C tool check')`
- The rules are path-relative, so `bash scripts/gate.sh` already covers poplar and dubplate when run from the repo root. `bash scripts/gate.sh --fresh` is already allowed, but neither Go repo's `gate.sh` accepts it. Both exit 2.
- There are no `go test` or `make` allow rules. `Bash(go vet *)` is allowed.
- Smallest change to make `--fresh` work:
  - poplar `scripts/gate.sh`: accept an optional `--fresh` and `exec cairn-run-gate --fresh 'make check'`. This replaces the `[ $# -ne 0 ]` guard, so it takes a small arg loop.
  - dubplate `scripts/gate.sh`: add `--fresh` to the `case` and to its usage strings.
  - The `scripts/gate.sh --fresh` permission already exists.
- Files touched: `/var/home/glw907/Projects/poplar/scripts/gate.sh`, `/var/home/glw907/Projects/dubplate/scripts/gate.sh`. Optionally the `--fresh` mention in each repo's CLAUDE.md (poplar:60, dubplate:78). Doc text is not otherwise checked.
- Complication: both scripts carry a comment saying the wrapper accepts a fixed flag set so that no free-form argument reaches `bash -c`. The change must keep that (a fixed `--fresh` flag only).
- Complication: poplar's script header says "The wrapper takes no arguments".
- Complication: cairn-cms/tool has no gate script, so it takes the bare `cairn-run-gate --fresh 'make -C tool check'` form. That form is not allow-listed.

**Row 5: tui-visual-verify**
- `/var/home/glw907/Projects/standards/plugins/standards/skills/tui-visual-verify/SKILL.md`: 838 words. It is a single file (no references dir).
- Sections, with lines per section:

| Lines | Section |
|---|---|
| 14 | TUI visual verification (title) |
| 13 | What the field does, and where it stops |
| 33 | The harness |
| 12 | The matrix |
| 14 | Grading |
| 7 | Owner reports |

- Matrix text (lines 66-76), verbatim:
  - "A gate run covers: every surface at the owner's real window size; both themes (launch kitty with the light ground so the app's background query answers light); every rung boundary pair from the design language, in both directions; below the floor; the pointer vocabulary (each advertised click target, one wheel notch, Esc); the states the live app cannot reach on demand (modal, toast, banner, offline) through the repo's fixture viewer; the degrade profiles; and the ratified exemplar painted by the same terminal as the reference image. Write a manifest that says what each capture claims to show."
- There is no fixed screenshot count.
- Line 3 (description) already says "at every gate that demos a TUI". Line 15: "a TUI claim is verified when a screenshot of a real [terminal]..." Other relevant lines: harness `kitty-headless-shot [-o OUTDIR] [-t dark|light] [-s COLSxROWS] -c CMD STEP...` (line 53); step verbs `resize:COLSxROWS`, `shot:NAME` (58-60).
- Grading (line 77 onward) requires fresh-context vision graders per capture group, an adversarial refuter for each STRUCTURAL finding, and an auditor.
- Smaller tier: not found. The skill has no quick, smoke, or minimum tier. It has one "gate run" matrix plus an "Owner reports" path.
- poplar uses the skill: `poplar/CLAUDE.md:46` says "mandatory before any claim...", and the gate captures run through `poplar/scripts/gate-captures` and `poplar/scripts/kitty-shot`.
- Smallest change: add a short "Spot check" paragraph or sub-heading under "The matrix" (one surface, one theme, one size, no fan-out graders; the main loop views the PNG itself), and say when it applies.
- File touched: `/var/home/glw907/Projects/standards/plugins/standards/skills/tui-visual-verify/SKILL.md`.
- Complication: the standards repo takes changes by pull request (`README.md:39`, the `validate` workflow). The plugin is auto-updated by the marketplace (`autoUpdate: true` for glw907-standards in `settings.json`).
- Complication: poplar's own CLAUDE.md:46-50 restates the mandate and the gate captures, so a tier there may need a matching edit. Not read in full.

**Row 6: Cobra skill**
- Full `description:` (`/var/home/glw907/Projects/standards/plugins/standards/skills/golang-spf13-cobra/SKILL.md:3`, quoted string in frontmatter), 720 characters:
  "Golang CLI command tree library using spf13/cobra — cobra.Command, RunE vs Run, PersistentPreRunE hook chain, Args validators (NoArgs, ExactArgs, MatchAll, custom), persistent vs local flags, command groups, ValidArgsFunction, RegisterFlagCompletionFunc, ShellCompDirective, usage/help template customization, man-page and markdown doc generation, and testing with SetArgs/SetOut/SetErr. Apply when using or adopting spf13/cobra, or when the codebase imports `github.com/spf13/cobra`. For configuration layering alongside cobra, see the `samber/cc-skills-golang@golang-spf13-viper` skill. For general CLI architecture (project layout, exit codes, signal handling, I/O patterns), see `samber/cc-skills-golang@golang-cli`."
- Description lengths in the plugin (characters, whitespace-collapsed, quotes excluded), largest first:

| Chars | Skill |
|---|---|
| 720 | golang-spf13-cobra |
| 479 | dependency-upgrade |
| 461 | spec-plan-review |
| 442 | tui-visual-verify |
| 435 | backlog-sweep |
| 416 | go-conventions |
| 414 | svelte-check |
| 398 | log-issue |
| 377 | content-review |
| 372 | visual-fidelity |
| 371 | design-refinement |
| 366 | svelte-conventions |
| 364 | content-draft |
| 340 | elm-conventions |
| 331 | ts-conventions |
| 327 | python-conventions |
| 283 | bubbletea-design |
| 268 | cairn-figure |
| 266 | brainstorming |
| 243 | vale-fix |
| 234 | receiving-code-review |
| 233 | running-passes |
| 222 | vhs-cli-demos |
| 215 | vale-triage |
| 203 | vale-vocab |
| 201 | vale-setup |
| 192 | vale-ci |
| 150 | go-ship |
| 115 | daisyui |

- Vendored: yes. Evidence:
  - `/var/home/glw907/Projects/standards/THIRD-PARTY-NOTICES:38-42`: "Skill: golang-spf13-cobra / Source: https://github.com/samber/cc-skills-golang / Commit: 19a0626ae856 / License: MIT / Copyright (c) 2026 Samuel Berthe", followed by the MIT text.
  - `/var/home/glw907/.dotfiles/claude/.claude/tooling/vendored-skills.json`: entry `golang-spf13-cobra` with repo samber/cc-skills-golang, path skills/golang-spf13-cobra, branch main, commit 19a0626ae856, MIT, installed 2026-09-13, `"home": "standards"`.
  - The SKILL.md frontmatter has `metadata: author: samber`, `version: "1.1.2"`.
  - Only commit touching the skill: `baee1fa Move the copy-row skills into the plugin, with third-party notices`.
- Constraints on editing:
  - The manifest entry carries its own `description` overlay that is shorter than the current SKILL.md description. It stops at "...imports `github.com/spf13/cobra`." and drops the two "see the viewer/golang-cli" sentences. The manifest says that for `home: standards` entries `update-skills` writes to a branch of the standards clone and opens a pull request, and the `note` overlay never applies. Whether the `description` overlay applies there I did not confirm. The manifest `description` and the SKILL.md already disagree. Any edit should update both.
  - `claude-tooling-sync` (`/var/home/glw907/.dotfiles/bin/.local/bin/claude-tooling-sync`) enforces a 500-character description cap (`DESCRIPTION_CAP = 500`, line 62, "unless it carries a `paths:` key"). Cobra has `paths: - "**/*.go"` in its frontmatter, so it is exempt. That is how 720 characters passes.
  - Standards CI (`validate` workflow, `README.md:39`) runs `claude plugin validate`, the scan, the 500-line SKILL.md limit (`scripts/check-skill-lines.sh`) and the reference check. Changes land by pull request.
  - The next `update-skills golang-spf13-cobra` refetch rewrites the file from upstream, so local edits are lost unless captured in the overlay.
  - Cobra's `allowed-tools` frontmatter names `gopls`, `Bash(gopls:*)`, `LSP`.
- Smallest change to shorten the description: edit the `description:` line in the SKILL.md and mirror it in the manifest `description` overlay.
- Files touched: `/var/home/glw907/Projects/standards/plugins/standards/skills/golang-spf13-cobra/SKILL.md`, `/var/home/glw907/.dotfiles/claude/.claude/tooling/vendored-skills.json`.

**Repo state** (`git status --porcelain | wc -l`, branch, worktrees)

| Repo | Porcelain lines | Branch | Worktrees |
|---|---|---|---|
| dubplate | 0 | master | 1 (itself) |
| poplar | 0 | master | 5: main plus `approval-packets` (37aeaff3), `docs-layout` (e86a9376), `repo-organization` (4c561166, branch `worktree-repo-organization`, locked), `survey-pass-2` (bd299e7a) under `.claude/worktrees/` |
| sportsyou-notify | 0 | main | 1 |
| cairn-cms | 0 | main | about 100: main, `/tmp/rv456` (detached), roughly 90 `agent-*` worktrees under `.claude/worktrees/` (`agent-af671d59d784abdfd` locked), `docs-2b-close-handoff`, 9 `docs-eval-nm-*` (detached), `docs-final-5`, `docs-final-capture`, `reviewed-pages`, `setup-tooling-r12` (branch `setup-tooling-r18`, locked) |
| standards | 0 | main | 11: main, `standards-wt/{agent-first-3, plan-review-cairn-new-misses, plan-review-pass-3-misses, plan-review-pass-4-misses, plan-review-user-outcome, t14, t14s, t15}`, `.claude/worktrees/agent-first-4-residue`, `.claude/worktrees/model-review-audit` (detached) |

- Every repo is clean. The extra worktrees are other sessions' work.
- Per the one-executor-per-worktree rule, edits in standards (rows 5 and 6) should go on a branch or worktree, not by editing `main`.
- Go repos found: `ls /var/home/glw907/Projects/*/go.mod` gives dubplate, poplar, sportsyou-notify. cairn-cms's Go module is `cairn-cms/tool/go.mod` (no root `go.mod`). `poplar/tools/go.mod` and `cairn-cms/tool/tools/go.mod` are nested tool modules.