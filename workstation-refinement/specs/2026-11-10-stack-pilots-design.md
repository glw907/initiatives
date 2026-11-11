# Stack pilots: code intelligence, a changed-files gate lane, and smaller skills

Initiative: workstation-refinement

## Brief

This design builds the sixteen stack pilots of the refinement plan as two small passes and a set of backlog items, and approving it lets this session plan and launch both passes once Pass 3 has merged. You accepted the pilot tables with the plan on 2026-11-10. Each pilot is measured, and one that does not move its measure is reverted before the freeze starts. The design adds no permission rule, and it changes no guard.

### What changes

- Claude Code gets language servers for TypeScript and Go, and a Svelte one if its probe passes. A session can then ask for a definition or a type error instead of running `grep`.
- The workstation gate gets a lane that runs only the checks a change touches, and it prints how long each check took. The whole gate still runs at close.
- The gate lints bash with `shellcheck`. The thirty findings it has today are fixed in the pass.
- `bluefin-admin.md` and the Cloudflare inventory split into one file for each topic, so a session reads the secrets rules without the other 26,000 bytes.
- The Playwright browser server is pinned to one version, and the pass measures the Playwright command-line tool against it on one page check.
- The Go conventions skill loses the advice that restates the standard Go guides. A rule that loads when a session opens a Go file tells it to load the skill.
- The terminal screenshot check gets a one-screenshot tier for a small edit, and the cobra skill's description shrinks.
- Each change that belongs to a product repo becomes a backlog item there and rides that repo's next pass. Nothing is pushed to a site, since a push deploys it.
- The per-project plugin move is dropped, if you take the recommendation below.

### If you approve

1. This session waits for the three Pass 3 pull requests to merge, then writes one plan for each repo (standards, workstation) and has each reviewed once. This approval covers planning without you.
2. It launches the standards executor, then the workstation executor, and each opens one pull request.
3. Each pull request merges under the rule that is live then. With Pass 2 and Pass 3 merged, a pull request with a green gate, an accepted review, and no question for you merges and leaves a digest line (D1). Anything else reaches you as one packet.
4. This session installs `gopls` and the two language-server plugins on pavilion after the merge. On thinkpad-x1 the same step is yours, in the report.
5. It files the backlog items in the product repos. On the four site repos the commit stays local until that site's next deploy.
6. It reads each measure, reverts a pilot that did not move, and starts the 30-day freeze (D6).

### Decide: When the Fastmail rollback goes

The plan retires `mx-switch.sh fastmail`, the one scripted way to point 907.life's mail back at Fastmail. The runbook still names it as the rollback and says Fastmail's mail signing stays valid until 30 days after the cutover, which is about 2026-11-21. Nothing on record says when your Fastmail account ends.

Source: `servers/docs/runbook.md:307-309` and `servers/docs/decisions.md`, which has no entry that Fastmail ended.

- Remove it on or after 2026-11-21, with a decisions entry that Fastmail ended (recommended)
- Remove it now
- Keep it, and drop the item from the plan

### Decide: Whether the plugins move to projects

The plan moves the cloudflare and tui-design plugins from every session to the projects that use them. Together they list about 4,200 characters of skill descriptions, near 1,000 tokens in a first turn of about 60,000. Moving them means a settings change in nine repos for cloudflare and three for tui-design, and a session that lacks the skill gets no warning.

Source: `research/2026-11-10-stack-pilots-facts-svelte.md`, and the Claude Code plugin loading page, which does not say that a background session loads a plugin enabled only in a project.

- Leave both where they are and drop this pilot (recommended)
- Move cloudflare to the repos with a Workers config, and leave tui-design
- Move both, as the plan says

### Worth knowing

The Go conventions skill is marked mandatory, and this design cuts it. Only advice that restates Effective Go or Go Code Review Comments goes, each cut is listed in the pull request with the passage it restates, and every rule of yours stays. The plan also said to allow the fresh gate call. No rule is needed: your settings already allow `bash scripts/gate.sh --fresh` and `bash scripts/gate.sh --scope-changed`, so poplar and dubplate only need their scripts to accept the first, and the new workstation lane takes the second as its flag.

### Standing answers

The run decides these seven cases without you.

1. A plan whose path minutes pass twice the estimate below stops, and the question reaches you as a packet.
2. An edit to `claude/.claude/settings.json` that auto mode refuses becomes a command for you in a packet, and the executor goes on with the rest. It does not try another form.
3. The Svelte language server is kept only if a probe session gets a type error back for a broken `.svelte` file. A probe that fails inside the task's estimate drops the server, with the reason in the pull request.
4. If Pass 3's check shows that a path-scoped rule does not load, the Go rule is not written and the sentence in `CLAUDE.md` stays.
5. A `shellcheck` finding whose fix would change what a script does is silenced on its line with the reason, and listed in the pull request.
6. The Playwright command-line tool is measured and not adopted. Adopting it would be a later change, after the freeze.
7. A pilot whose measure does not move within its window is reverted by a removal, which the freeze allows.

### Pre-flight

One step is yours, and it is the one Pass 3 already gave you.

- **[you: sign in again]** A `claude -p` run tonight still printed "this sign-in can end at any time from now until 2026-11-14". In a Ptyxis terminal, run `claude auth login` and finish the sign-in in Chromium. Check: `claude -p "say ok" --model haiku` prints no line that starts with "Warning: this sign-in".

Permissions checked: every task writes repo files in a pass worktree. The workstation pass adds two lines to `enabledPlugins` in `claude/.claude/settings.json`, which no Pass 1 probe covered, so standing answer 2 covers a refusal. It adds no `permissions.allow` rule and no auto-mode entry, deletes no deny rule, and edits no guard script. The probes install `svelte-language-server` and `@playwright/cli` into a temporary npm prefix, never globally. No task reads a credential or writes a store. This session runs `brew install gopls`, `claude plugin install`, `claude-tooling-sync apply`, and `stow` on pavilion after the merge, and each install is recorded in its manifest in the pull request.

### Estimate

The two passes come to 120 and 50 path minutes for workstation and standards. Each figure is the sum of the draft tasks on its longest chain, scaled by 0.7, the ninth-decile ratio of actual to planned path minutes in the workstation passes `pass-report` has scored.

### Models

The standards executor runs on Opus at medium, since choosing which Go advice is stock is judgment. The workstation executor runs on Sonnet at medium. Planning runs on Opus at high and each review on Opus at medium.

### Measures

Each pilot has one measure and a reading date, and the table says what counts as moved.

| Pilot | Measure | Before | Moved means |
| --- | --- | --- | --- |
| Language servers | Bash `grep` calls for each session in the TypeScript, Svelte, and Go repos | Read from 30 days of transcripts at launch | Lower after 14 days, with at least one language-server call a session |
| Gate lane | Median time of the lane a task runs | 112 seconds | Under 60 seconds over the pass's own tasks |
| Bash lint | None | 30 findings | The leg is green |
| Doc split | Bytes a session reads for one topic | 33,342 and 21,124 | The largest topic file is under 9,000 bytes |
| Playwright | Tool calls and bytes for one page check | Measured in the pass | Reported only |
| Go skill | Words in each load | 2,147 | 1,400 or fewer |
| Spot tier | Screenshots for a small edit | The full matrix | One |
| Cobra description | Characters | 720 | 500 or fewer |

### Backlog sweep

The scoped sweep read the workstation backlog at `7e05869` and folds one item in part.

| Item | Verdict | What happens |
| --- | --- | --- |
| workstation #68 | reword, fold part | The pass adds the missing test for `gate.sh --fresh`, in the lines it rewrites (5 minutes). The rest stays open |
| workstation #10 | keep | It asks for timing in `cairn-run-gate`'s records, which `dev-speed` owns. The new timing lines are what it would read |
| workstation #63, #8 | keep | Each still holds and is outside the pass's files |
| dubplate #105 | keep | It already asks for `--fresh` in `gate.sh` and the serial-runners setting, so no second item is filed |

The workstation backlog holds 47 open items and one lacks a stamp from the last 90 days, so no full sweep is due there. The standards repo has no backlog. Full sweeps are due in poplar (26 unswept), dubplate (110), and cairn-cms (97). This design runs no pass in those repos, so each sweep belongs to that repo's next pass design.

### Backlog items filed

The session files these with `standards:log-issue`, each tagged for this initiative.

| Repo | Item |
| --- | --- |
| poplar | Accept `--fresh` in `scripts/gate.sh`; set `run: allow-serial-runners: true` in `.golangci.yml`; drop the Go and terminal-check sentences that the new rule and tier replace |
| cairn-cms | Set `allow-serial-runners` in `tool/.golangci.yml`; run `docs-fact-checker` on Sonnet against the docs evals and keep Opus unless recall holds |
| dubplate | Trim `CLAUDE.md` (13,705 bytes) |
| ecxc-ski | Delete 12 dead hookify files and the duplicate `svelte` entry in `.mcp.json` |
| 907-life | Delete 11 dead hookify files; trim `CLAUDE.md` (8,090 bytes) |
| aksailingclub-org | Trim `CLAUDE.md` (12,869 bytes) |
| servers | The Fastmail rollback, as you decide above |

### The end-to-end check

After the merge and the installs, one `claude -p` run in a scratch TypeScript project asks for the definition of a symbol and must answer through the language server, and a second does the same for Go. The workstation pull request carries the lane's timing table, the leg list a one-file change selects, and a ledger that maps every section of the two split docs to its new file. The standards pull request carries the ledger of cuts from the Go skill.

### Out of scope

The pass adds no permission rule, changes no guard, and pushes nothing to a product repo.

- Node versions on the sites. Moving CI from Node 24 to 26 is a major, and it goes through the dependency skill in each site's next pass.
- `shfmt`. It would rewrite 69 of the 82 bash files and change no behavior.
- `aksailingclub-legacy`, which gets no item.
- A second gate lane slot and the light lane's heap limit, which `dev-speed` owns.

## Technical notes

### Passes and order

| Pass | Repo | Launch from | Model | Class | Path minutes |
| --- | --- | --- | --- | --- | --- |
| `standards-refinement-4` | `glw907/standards` | `~/Projects/standards` | `claude-opus-5-5`, `medium` | `runner` | 50 |
| `dotfiles-refinement-4` | `glw907/workstation` | `~/.dotfiles` | `sonnet`, `medium` | `runner` | 120 |

Both wait for Pass 3. The standards pass edits `scripts/check-skill-lines.sh`, which `glw907/standards#18` also edits, and the workstation pass edits `CLAUDE.md`, `settings.json`, and the docs that Pass 3's workstation pull request rewrites. The plans are written against the merged `main` of each repo. The standards pass merges first, since the workstation pass vendors the cobra description.

This session (`start-claude-session`) is the conductor the design asks for. It launches both, merges or sends the packet, runs the host steps, files the backlog items, and reads the measures.

### Files

Standards, under `plugins/standards/skills/`: `go-conventions/SKILL.md` (cut to 1,400 words or fewer), `tui-visual-verify/SKILL.md` (a "Spot check" paragraph under "The matrix": one surface, one theme, one size, read in the main loop), `golang-spf13-cobra/SKILL.md` (description to 500 characters or fewer). At the root: `scripts/check-skill-lines.sh` (a word cap for `go-conventions`) and `tests/`.

Workstation:

- `claude/.claude/settings.json`: `typescript-lsp@claude-plugins-official` and `gopls-lsp@claude-plugins-official` in `enabledPlugins`.
- `bluefin/Brewfile`: `brew "gopls"`.
- A local plugin holding `.lsp.json` for `svelteserver --stdio`, placed where `claude-tooling.md` puts a local plugin, and the manifest line for `svelte-language-server`. Probed with `claude --plugin-dir` before it is kept.
- `claude/.claude/tooling/mcp-servers.json`: `@playwright/mcp` pinned to the version current at the pass (0.0.85 today). `claude-tooling-sync apply` then restores the `--executable-path` flag the live entry has lost.
- `scripts/check.sh`: `--changed`, `--leg NAME`, `--plan`, and one timing line for each leg, after the servers repo's `check.sh`. `scripts/gate.sh` forwards `--scope-changed` as `--changed` and keeps `--fresh`.
- `scripts/check.sh` gains a `shellcheck -S warning` leg, and about 24 scripts get their fixes (16 of the 30 findings are SC2164).
- `.claude/skills/dotfiles-pass/SKILL.md`: the fast lane becomes `bash scripts/gate.sh --scope-changed`, and the gate stays `bash scripts/gate.sh`.
- `claude/.claude/docs/bluefin-admin.md` and `cloudflare-estate-inventory.md` become short indexes over topic files. The section-named references are re-pointed to paths, which `check-claude-refs.py` checks: `CLAUDE.md`, `proton-pass/SKILL.md`, `check-drift`, `bootstrap.sh`, and the inventory's cross-reference.
- `claude/.claude/rules/go.md`, new, with `paths` for `**/*.go`: load `standards:go-conventions` before writing or reviewing Go, and `standards:elm-conventions` for Bubble Tea. The matching sentence leaves `CLAUDE.md`.
- `claude/.claude/tooling/vendored-skills.json`: the cobra overlay description.
- `tests/**`, `BACKLOG.md`, `docs/STATUS.md`.

### How each mechanism fails

- **Language server.** A missing binary shows as a row in `/plugin` under Errors, and the session goes on without the server. The docs do not say a session fails to start. The Svelte entry takes `command`, `args`, and `extensionToLanguage` only, since an unknown key fails validation.
- **`--changed`.** With no changed file it runs the legs that always run and says so. A changed file that no leg claims runs every leg. A changed-lane run has its own gate string, so its receipt never stands for the whole gate at close.
- **`--leg NAME`.** An unknown name exits 2 and lists the legs.
- **`shellcheck` leg.** A finding at warning level or above fails the gate and names the file and code. A missing `shellcheck` fails the leg, never skips it.
- **Doc split.** A reference to a path that no longer exists fails `check-claude-refs.py`, as it does today.
- **Go rule.** It loads when a session reads or edits a matching file. Whether a subagent loads a user-level rule is not documented, so the plan probes it with a marker line, and standing answer 4 covers a miss.
- **Playwright pin.** A pinned version stops moving with upstream, so the version joins the dependency sweep through the manifest.
- **Backlog items on a site.** The commit is local. A session that later pushes that site's `main` carries it, and the item says so.

### Sources

The facts are in `research/2026-11-10-stack-pilots-facts-svelte.md`, `-go.md`, and `-shell.md`, read on 2026-11-10. The Claude Code facts come from `code.claude.com/docs/en/plugins/code-intelligence.md`, `plugins/loading.md`, `memory.md`, and `worktrees.md`. The Playwright tool is `@playwright/cli` (`github.com/microsoft/playwright-cli`), whose README says a command-line call costs fewer tokens than the server and gives no figure.
