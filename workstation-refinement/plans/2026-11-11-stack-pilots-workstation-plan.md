# Stack pilots, workstation: language servers, a changed-files lane, a bash lint, and split docs

Initiative: workstation-refinement

Design: `../specs/2026-11-10-stack-pilots-design.md`, approved by Geoff on 2026-11-11. On its two
`### Decide:` blocks he chose "Remove it on or after 2026-11-21", which becomes a dated backlog
item in the servers repo that the conducting session files, and "Leave both and drop the pilot",
so no plugin moves to a project. This plan builds the design's "Workstation" list under "Files"
and the workstation rows of its "Measures" table (language servers, gate lane, bash lint, doc
split, Playwright). The Go skill, spot tier, and cobra rows are the standards pass's.

Estimate: 120 path minutes, the design's figure. The raw path figures below sum to 176, scaled by
the design's 0.7 ratio to 123. Path ceiling: 240 minutes of work, twice the design's figure
(design standing answer 1). A plan over 240 goes back to Geoff as a packet before launch; the raw
sum is under it, so this one does not.

Risk class: `runner`, as the design's "Passes and order" table says. One of the thirty
`shellcheck` findings is in `bin/.local/bin/check-drift`, which the `dotfiles-pass` path map
lists as `auth-data`, and an edit there would raise the pass's class past what Geoff approved. So
no task edits `check-drift`. T5's leg excludes that one code for that one file, and T11 files the
fix as a backlog item for a later pass. Every task is `runner` or `ordinary`.

Executor: `dotfiles-refinement-4`, `sonnet` at `medium`, as the design's "Models" paragraph sets.
Adapter: `dotfiles-pass`. Gate: `bash scripts/gate.sh`. Fast lane, from T1 on:
`bash scripts/gate.sh --scope-changed`, which this pass adds. The repo has no CI, so the gate is
the only verdict. Push target: `glw907/workstation`. The conducting session launches it from
`/var/home/glw907/.dotfiles` with:

    claude --bg --model sonnet --effort medium --name dotfiles-refinement-4 "$(cat /var/home/glw907/Projects/initiatives/.claude/worktrees/workstation-refinement/workstation-refinement/plans/2026-11-11-stack-pilots-workstation-prompt.txt)"

It takes no `--add-dir`, as `dotfiles-refinement-3` read the same record without one. The
conducting session then reads `~/.claude/jobs/<id>/state.json`: `needs: "send a prompt to start"`
is a failed launch, and a stray job ends with `claude stop <id>`.

## Pre-flight

Reviewed: one `standards:plan-reviewer` read
(`2026-11-11-stack-pilots-workstation-review-mechanics.md`), folded by the planning session.
Verdict: fix, with three blocking findings and nine notes, all folded. 1: the changed set is the
working tree against `HEAD`, and each task runs the lane before it commits (T1, "Tasks"). 2: T9
serves its page over `http://127.0.0.1` and closes the tool's daemon. 3: T1 defines a claim, says
which claims the always-run legs hold, and names the shebang test T5 uses. 4: T5's proof runs in
a scratch clone. 5: standing answer 8 names a split point. 6: the leg count, the section bytes,
and the fork's path figure are corrected. 7: the reference list gains four lines and T3 says
which re-pointed references the gate checks. 8: the thinkpad-x1 line survives a missing server
entry. 9: the fork lists every line a restored T4 changes. 10: T8's dispatch is in the foreground
and carries a measured length. 11: the `defaultEnabled` sentence is corrected. 12: T10 is folded
into T7. `claude-launch-guard` looks under `docs/plans/`, not `plans/`, so the conducting session
reads this line and the next by eye before launch.

One item is Geoff's before launch, below. The design's one `[you]` step, the new sign-in, is the
one Pass 3 already gave him, and the check below confirms it. The merge digest or the close packet
carries one more: on thinkpad-x1, pull and install (see "Hosts").

### [you: choose what happens to the `check-drift` finding]

The design says "The thirty findings it has today are fixed in the pass" and sets the pass's class
at `runner`. The two cannot both hold. One finding, SC2140 at `bin/.local/bin/check-drift:173`,
sits in a script the `dotfiles-pass` path map lists as `auth-data`, and "a path in both classes
takes the higher". The conducting session sends the choice to Geoff in one pre-launch packet with
the standards plan's item, and the launch message names his choice by its bold words.

- **Leave it and file the fix (recommended).** The pass stays `runner`. The `shellcheck` leg
  excludes SC2140 for that one file, T11 files a backlog item, and twenty-nine findings are
  fixed. This plan is written for this choice.
- **Fix it in this pass.** The pass becomes `auth-data`. A task T4 returns: a failing test first
  in `tests/check-drift-proton.test.sh`, then the one-line requote, 12 minutes. The close adds one
  `standards:web-auth-security-reviewer` read, 4 minutes, and the pull request reaches Geoff as a
  packet in place of landing under D1. The raw path is 192 minutes, still under the ceiling.
  Before launch the planning session restores T4 and changes each line that rests on its
  absence: the "Risk class" paragraph, T5's exclusion and the acceptance lines that prove it,
  T11's new backlog item, the Outcome's "Twenty-nine", item 4 of the pull request body, the
  security read under "Close", the "Path" sums, and the prompt's line that the executor never
  edits `check-drift`.

Permissions checked: every task writes repo files in the pass worktree under
`/var/home/glw907/.dotfiles/.claude/worktrees/refinement-4` and pushes one branch to
`glw907/workstation`, which the launch prompt names. The only `settings.json` change is two added
lines in `enabledPlugins`, `typescript-lsp@claude-plugins-official` and
`gopls-lsp@claude-plugins-official` (T7). No Pass 1 probe covered an added `enabledPlugins` line,
so standing answer 2 covers a refusal. The pass adds no `permissions.allow` rule and no `autoMode`
entry, deletes or edits no deny rule and no existing `autoMode` entry, and edits no guard script
(`claude-secret-guard`, `claude-merge-guard`, `claude-launch-guard`, `claude-block-pass`,
`claude-tierguard`, `claude-tail-guard`; none has a `shellcheck` finding, so T2 leaves them alone).
The live `settings.json` already allows `bash scripts/gate.sh --scope-changed` (`:56`), the lane
T1 adds. T3 and T8 edit `claude/.claude/CLAUDE.md`, which Pass 3 read as outside auto-mode entry
1, so a refusal is possible; standing answer 9 covers it. No task edits an `auth-data` path:
`check-drift`, `secrets/**`, and `bash/.bashrc` are left alone. Standing answer 10 covers a
refusal of any other edit. The probes install
`svelte-language-server`, `svelte`, `typescript`, and `@playwright/cli` into a temporary npm prefix
under `$CLAUDE_JOB_DIR/tmp`, never globally. The executor runs `claude -p` five times (two in T6,
one in T8, two in T9), each from a scratch directory under `$CLAUDE_JOB_DIR/tmp`, and reads one
file of the public `glw907/standards` repo through `gh api` (T7). No task reads a credential or
writes a store. The executor never runs `brew install`, `mise install`, `claude plugin install`,
`claude mcp`, `claude-tooling-sync apply`, or `stow`; those are the conducting session's steps
under "Hosts".

The conducting session checks before launch, each as its own command:

1. `standards-refinement-4` has merged, and `gh api
   repos/glw907/standards/contents/plugins/standards/skills/golang-spf13-cobra/SKILL.md --jq .sha`
   prints a sha. T7 reads that file.
2. `glw907/workstation#228` (Pass 3) merged on 2026-11-11 as `8ca94d9`, and Pass 3's "Hosts"
   steps ran on pavilion. The anchors below were re-read against `origin/main` at `8d1c6f4` that
   day. If `origin/main` has moved past `8d1c6f4` at launch, the conducting session re-reads them
   again, corrects this file, and commits it on branch `workstation-refinement`. A change that
   leaves an item of the design's "Workstation" list without a home is a design change and goes
   to Geoff as a packet before launch.
3. From `/var/home/glw907/.dotfiles`: `git fetch origin`, the branch is `main`, `git status
   --porcelain` prints nothing, `git rev-list --count HEAD..origin/main` prints 0, and `git
   check-ignore -q .claude/worktrees/x` exits 0.
4. `pgrep -f /var/home/glw907/.dotfiles/.claude/worktrees/refinement-4` prints nothing, `git
   worktree list` shows no `refinement-3` (Pass 3's "Hosts" step 7 removes it), and `claude agents
   --json` lists no live session whose directory is under `~/.dotfiles` other than sessions that
   only read.
5. `gh pr list -R glw907/workstation --state open` shows no pull request touching this pass's files
   other than these, open on 2026-11-11: #131 (`CLAUDE.md`) and #85 (`bluefin/Brewfile`). No
   worktree or session holds their branches, so neither holds the launch; the pull request body
   lists them. #86 edits only `claude-tail-guard`, which this pass leaves alone. #166 was closed
   on 2026-11-11 at Geoff's choice.
6. `gh api repos/glw907/workstation --jq .permissions.push` prints `true`.
7. `claude -p "say ok" --model haiku` answers from `$CLAUDE_JOB_DIR/tmp` and prints no line that
   starts with "Warning: this sign-in".
8. `npm view @playwright/mcp version`, `npm view svelte-language-server version`, `npm view
   @playwright/cli version`, and `brew info --json=v2 gopls --jq` (or `brew info gopls`) are read.
   On 2026-11-11 they were 0.0.85, 0.18.6, 0.1.24, and 0.24.0. A newer `@playwright/mcp` replaces
   0.0.85 in T7, and a newer `svelte-language-server` minor replaces 0.18 in T6, in this file.
9. The language-server measure's before figure: over the 30 days before launch, the Bash calls
   whose command starts with `grep` or `rg`, per session, in the transcripts under
   `~/.claude/projects/` for the TypeScript, Svelte, and Go repos. The conducting session names the
   repos, records the figure and its method in STATUS on `workstation-refinement`, and gives it to
   the executor in its launch message for the pull request body.

### Anchors, as of `8d1c6f4`

Read on 2026-11-11 at `e9587ff`, the head of `glw907/workstation#228`, and re-read after its
merge against `origin/main` at `8d1c6f4`. That tree differs from `e9587ff` only in `BACKLOG.md`,
where item #69 added three lines.

- `scripts/check.sh`: 102 lines. `:12` `cd "$(dirname "$0")/.."` (SC2164), `:15-23` `run()`,
  `:25-35` `check_bash_syntax`, `:37-94` the legs (42 `run` calls; `:60` pytest over `tests/`,
  `:73` the check-drift Proton Pass test, `:77` the `cairn-run-gate` test, `:89-93` the context
  budget, word caps, role loads, `check-claude-refs.py`, and tooling-sync lint, `:94` gitleaks),
  `:98` `GATE: all checks passed`.
- `scripts/gate.sh`: `:10` `cd` (SC2164), `:11-15` the `case` that accepts only `--fresh`, with
  `usage: scripts/gate.sh [--fresh]`. It runs `cairn-run-gate "${args[@]}" 'bash scripts/check.sh'`
  under `CAIRN_GATE_LANE=light`. `tests/cairn-run-gate.test.sh:495-498` tests only that `--bogus`
  exits 2.
- The servers repo's `scripts/check.sh:1-80` is the model for the flags: `--changed`, `--plan`,
  `--leg` (repeatable), a `SERVERS_CHANGED_FILES` override, and a changed set of `git diff
  --name-only origin/main...HEAD`, `git diff --name-only HEAD`, and `git ls-files --others
  --exclude-standard`.
- `shellcheck -S warning` over the 81 tracked files whose first line matches `^#!.*bash`, the test
  `check_bash_syntax` uses (`bash/.bashrc` has no shebang and is outside it): 30 findings in 25
  files. SC2164 is 17 of them (`scripts/check.sh`, `scripts/gate.sh`,
  `scripts/check-guidance-cite.sh`, `tests/vale/run-fixtures.sh`, and 13 `tests/*.test.sh`). The
  rest: `bash/.bash_blog_functions` SC2038, SC2155 (3), SC2207; `cairn-run-gate` SC2188;
  `check-drift` SC2140; `claude-context-budget` SC2088; `monitor-subscribe` SC2034 (2);
  `update-kitty` SC2034; `tests/phonebook-units.test.sh` SC2043; `tests/secret-receive-pass.test.sh`
  SC2034.
- `bin/.local/bin/check-drift:173`: `path=none*) warn "Claude's agent: none on this host yet
  (Geoff creates <host>-claude; bluefin-admin.md "Secrets")" ;;`, the SC2140 line.
  `tests/check-drift-proton.test.sh:52-53` asserts "Claude's agent: none on this host yet" under
  `STUB_CLAUDE="path=none host=h"`.
- `claude/.claude/docs/bluefin-admin.md`: 33,342 bytes. `##` headings with section bytes, as the
  plan review counted them: `:18` Software-tier policy (3,670; `###` at `:47`, `:66`), `:85`
  Command map (2,420), `:121` /tmp (831), `:133` Calm desktop (1,194), `:156` gsettings (815),
  `:169` Update cadence and rollback (1,976), `:201` /etc drift discipline (5,096), `:263`
  Browsers (2,657; `###` at `:283`), `:303` Headless real-terminal capture (1,408), `:325` SELinux
  (539), `:340` "Secrets: installing, receiving, and Proton Pass" (6,872), `:423` Phone checks
  (1,345), `:442` Google Workspace (gws, clasp) (2,492), `:476` Email (1,152). Lines carry
  `<!-- host-ok -->` markers that `check-claude-refs.py` honors.
- `claude/.claude/docs/cloudflare-estate-inventory.md`: 21,124 bytes. `:11` API token scheme
  (8,629), `:97` Authorization (8,447), `:200` What's installed (2,732), `:236` Regenerate (627).
  Neither of the two large sections has a `###` heading. "API token scheme" holds a numbered
  list that starts after "The scheme:" at `:36`.
- References to the two docs by section or path: `CLAUDE.md` `:35` (browser work), `:40` (sudo),
  `:42` (tiers), `:47` (calm desktop), `:71` (inventory), `:87` ("Secrets");
  `proton-pass/SKILL.md:10` ("Secrets"); `google-sheets/SKILL.md:13` and `:30` ("Google Workspace
  (gws, clasp)"); `fastmail-api` `:5` ("Email"); `instructions/ai-operational-rules.md:17`;
  `docs/claude-md-archive.md:38`; `bluefin-admin.md:415` (to the inventory); the inventory's `:198`
  ("Secrets"); `docs/oom-defense.md:6`; `docs/test-accounts.md:68` and `:88`; `docs/STATUS.md:79`
  ("Update cadence and rollback"); `check-drift:173`; `bootstrap.sh:448` ("Secrets");
  `kitty-headless-shot:97` and `:123` ("tier 5"); `cleanroom:142`; `bluefin/SECOND-WORKSTATION.md:25`;
  `.claude/skills/dotfiles-pass/SKILL.md:55` (whole file, for tier manifests). Left alone:
  `secrets/registry.md:276`, `:393`, `:719` (`auth-data`, whole-file refs the index serves),
  `tests/test_claude_block_pass.py:287` (a fixture string), `BACKLOG.md:99`, `:203`, and `:224`
  (item text that cites the docs as they stood), `docs/model-review/2026-11-01-proposed.diff:4`
  (a record file), and history and record files.
- `scripts/check-claude-refs.py:110-143` and `:216-228` check a reference only when it is a
  backticked `~/` span in a `.md` file under `claude/.claude`. A re-pointed line in
  `bootstrap.sh`, `kitty-headless-shot`, `cleanroom`, `docs/STATUS.md`, or the adapter is outside
  that check.
- `claude/.claude/CLAUDE.md`: 120 lines, at the 120 cap `claude-context-budget` enforces. `:60-65`
  the "Tool languages" paragraph; its `:63-65` sentence reads "**Invoke `standards:go-conventions`
  before any Go code**, `standards:elm-conventions` for bubbletea, and `standards:tui-visual-verify`
  before any TUI claim or gate: only a screenshot of the real terminal is evidence."
- `claude/.claude/rules/vale.md`: `paths:` as a YAML block list (`"**/.vale.ini"`,
  `"**/styles/**"`); its first heading is `# Vale in a repo on this workstation` (`:7`). Pass 3's
  probe showed a path-scoped user rule loads in a `claude -p` main session. Whether a subagent
  loads one is unprobed.
- `claude/.claude/settings.json`: `:56` allows `bash scripts/gate.sh --scope-changed`; `:356-361`
  `enabledPlugins` holds four entries.
- `bluefin/Brewfile`: `:52` `brew "go"`, `:53` `brew "gofumpt"`, `:72` `brew "shellcheck"`, `:86`
  `brew "typescript-language-server"`. No `gopls`.
- `mise/.config/mise/config.toml`: `[tools]` with `node = "lts"` and `"npm:@google/clasp" = "3"`.
  It is the mise tier's manifest.
- `claude/.claude/tooling/mcp-servers.json`: `playwright` runs `npx -y @playwright/mcp@latest
  --executable-path /usr/bin/chromium-browser`. The live `~/.claude.json` entry lacks the
  `--executable-path` pair. `claude-tooling-sync apply` (`:142-155`) adds only servers missing
  from user scope, so the live entry is replaced by a remove and an apply ("Hosts" step 2).
- `claude/.claude/tooling/vendored-skills.json:15-25`: `golang-spf13-cobra`, whose `description`
  is 484 characters. The standards plan's T3 sets the plugin's `SKILL.md` description to this
  text, so T7's cobra check expects no edit.
- `claude/.claude/docs/claude-tooling.md`: `:10-26` the "Layout" table, which has no row for a
  local plugin; `:149-151` the plugin prose. A folder under `~/.claude/skills/` holding
  `.claude-plugin/plugin.json` loads every session as `<name>@skills-dir`, with no install and no
  `enabledPlugins` line (Claude Code's plugin loading page); the manifest's `defaultEnabled`
  decides, and the plugins reference says it "Defaults to `true`". `~/.claude/skills` holds one
  symlink per skill, so a new folder needs `stow -R claude`; `~/.claude/docs` and `~/.claude/rules`
  are whole-directory links, live on merge. Whether a stowed symlink under `~/.claude/skills`
  loads as a plugin is unprobed, and T6's probe uses `--plugin-dir`, so "Hosts" step 9 is the
  first check of it.
- `.claude/skills/dotfiles-pass/SKILL.md:27`: "**Fast lane**: The same command. It takes about 76
  seconds, so no narrower lane exists." `:55` cites `bluefin-admin.md` for tier manifests.
- `BACKLOG.md`: #69 `:12`, #68 `:15`, #8 `:73`, #63 `:86`, #10 `:110`. `## Done` at `:143`.
- Claude Code 2.1.322. `typescript-lsp` and `gopls-lsp` are in `claude-plugins-official`, each
  with `lspServers`. `typescript-language-server` is on `PATH` from Homebrew.

## Outcome

Claude Code sessions on both hosts get language servers for TypeScript and Go, and a Svelte one if
its probe passes. The workstation gate has a lane, `bash scripts/gate.sh --scope-changed`, that
runs only the legs a change touches plus the legs that always run, and every leg prints its time.
The gate lints bash with `shellcheck -S warning`. Twenty-nine of the thirty findings are fixed or
silenced with a reason, and the one in `check-drift` is excluded and filed.
`bluefin-admin.md` and `cloudflare-estate-inventory.md` are short indexes over one file per topic,
each under 9,000 bytes. `@playwright/mcp` is pinned to one version and the live entry regains
`--executable-path`. A path-scoped rule tells a session that opens a Go file to load the Go
skill. No guard and no permission rule changes.

### The end-to-end check

Two parts:

1. In the pull request body: the lane timing table (each leg's seconds from the close's full run,
   and the median `--scope-changed` run over the pass's tasks against the 112-second before
   figure), the leg list three one-file changes select, the section-to-file ledger for both split
   docs, and each measure the pass can read.
2. After the merge and the installs ("Hosts" step 10), one `claude -p` run in a scratch TypeScript
   project asks for the definition of a symbol and answers through the `LSP` tool, and a second
   does the same for Go.

## Backlog sweep

The design's scoped sweep, read at `7e05869`, is landed by T11. #68 is reworded, since T1 adds the
`gate.sh --fresh` test it asks for; the rest stays open. #10, #63, and #8 keep. dubplate #105
keeps and is not this repo's. The conducting session files the design's product-repo items and the
dated servers item ("Conductor").

## Tasks

Paths are relative to the worktree root. Every tool this pass changes is run as
`bin/.local/bin/<tool>` from the worktree root, in a check, a test, and a `scripts/check.sh` line
alike, never by bare name; a bare name resolves to the copy stowed from the main checkout. A check
that must be shown to fail runs against a scratch copy under `$CLAUDE_JOB_DIR/tmp` or a temporary
commit that is then reset, never `git stash`, whose stack other sessions share. The task figures
include about 1.5 minutes of gate run each; a wait on the gate lock is extra. From T2 on, each task
runs the fast lane, `bash scripts/gate.sh --scope-changed`, before it commits, since the lane
reads the working tree's changes against `HEAD`. T1, the merge of each pair, and the
close run the whole gate.

**T0. Set up and take the before picture (5 min).** Outcome: the worktree `refinement-4` exists,
cut from `origin/main`. Before any edit the executor saves under `$CLAUDE_JOB_DIR/tmp`: the byte
size of the two docs; `shellcheck -S warning -f gcc` over every tracked file whose first line names
bash (the same set as `check_bash_syntax`), with the count per code; and the full gate's time from
`cairn-run-gate --records <worktree> <branch>` after one `bash scripts/gate.sh`. Class: `ordinary`.
Acceptance: the gate passes on the untouched tree; the three files exist and are not empty; the
finding count is 30, or the pull request body names the new count.

**T1. The lane flags and timing in `scripts/check.sh` and `scripts/gate.sh` (35 min).** Outcome:

- `scripts/check.sh` takes `--changed`, `--plan`, and `--leg NAME` (repeatable), after the servers
  repo's form (Anchors). Each `run` call gains a short leg name and a claim. A claim is one
  extended regex over repo-relative paths: the leg's test file, the scripts it exercises, and
  their fixtures. A claim may add one content test, `shebang-bash`, which holds for a changed
  file that exists and whose first line matches `^#!.*bash`. Only the `bash -n` leg and T5's
  `shellcheck` leg use it. A change to `scripts/check.sh` or `scripts/gate.sh` selects every leg.
- `--changed` takes the changed set from `git diff --name-only HEAD` and `git ls-files --others
  --exclude-standard`. When both are empty it takes `git diff --name-only HEAD~1..HEAD`, so a
  run on a clean tree reads the last commit. `CHECK_CHANGED_FILES` (newline-separated) replaces
  the set when it is set, for tests. The set never includes `origin/main...HEAD`, which would
  hold `scripts/check.sh` from T1 on and select every leg in every later task.
- `--changed` runs the legs whose claim matches a changed path, plus four legs that always run:
  gitleaks, retired names, `check-claude-refs.py`, and tooling-sync lint. A changed path counts
  as claimed when any leg's claim matches it, the always-run legs included. Their claims:
  `check-claude-refs.py` holds `^claude/\.claude/.*\.md$`; retired names holds
  `^(BACKLOG|README)\.md$|^docs/`, the prose no test reads; tooling-sync lint holds the paths
  the tool reads; gitleaks holds none. With no changed file the run takes only the four and
  prints one line saying so. A changed path that no leg claims selects every leg and prints the
  path.
- `--plan` prints the legs that would run, one per line, and runs none. `--leg` with a name no leg
  has exits 2 and prints every leg name.
- Every leg that runs prints one timing line after its output, `-- <name>: <n>s`, and the run ends
  with one summary line giving the legs run, the legs skipped, and the total seconds, before
  `GATE: all checks passed`, which stays the exit line.
- `scripts/gate.sh` accepts `--fresh`, `--scope-changed`, or both in either order. `--fresh`
  passes through to `cairn-run-gate`. `--scope-changed` makes the gate string `bash
  scripts/check.sh --changed`, so its receipt never stands for the whole gate. Any other argument
  exits 2 with `usage: scripts/gate.sh [--fresh] [--scope-changed]`.
- Both SC2164 findings (`check.sh:12`, `gate.sh:10`) are fixed with `|| exit 2`.
- A new `tests/check-lanes.test.sh`, registered in `scripts/check.sh` as its own leg, proves with
  `CHECK_CHANGED_FILES` and `--plan` (no leg runs): a doc change selects fewer legs than the whole
  list and includes the always-run legs; `BACKLOG.md` selects only the always-run legs; an empty
  set selects only those and prints the line; an unclaimed path selects every leg; a change to `scripts/check.sh` selects every leg; `--leg` twice
  selects both; `--leg bogus` exits 2 and lists the names. With a stub `cairn-run-gate` first on
  `PATH` that prints its arguments, it proves `gate.sh --fresh` passes `--fresh`, `gate.sh
  --scope-changed` passes the `--changed` string, both together pass both, and `gate.sh --bogus`
  exits 2. That `--fresh` case is #68's missing test.

Files: `scripts/check.sh`, `scripts/gate.sh`, `tests/check-lanes.test.sh`. Class: `runner`.
Acceptance: the new test passes; `shellcheck -S warning` prints nothing for the three files; a full
`bash scripts/gate.sh` prints a timing line for each of the legs and the summary line;
`CHECK_CHANGED_FILES=claude/.claude/docs/bluefin-admin.md bash scripts/check.sh --changed --plan`
lists fewer legs than `bash scripts/check.sh --plan`, and the same run with `BACKLOG.md` lists
only the four always-run legs; the gate passes. The executor pushes after T1
and opens a draft pull request.

**T2 and T3 are a pair** (disjoint files: T2 touches only the 22 scripts below, and T3 touches no
script that has a finding). Each goes to one subagent (`model: "sonnet"`, effort `medium`,
`isolation: "worktree"`, description `dotfiles-refinement-4 task <n>`), which commits and never
pushes. Each pair runs the fast lane before its commit. The session merges both and runs the
whole gate, `bash scripts/gate.sh`, since a clean tree after two merges would show the lane only
the second merge. It reads each pair worktree's gate records for the timing table before the
worktrees go.

**T2. `shellcheck` fixes (20 min).** Outcome: the 27 findings in the 22 files other than
`scripts/check.sh`, `scripts/gate.sh` (T1), and `bin/.local/bin/check-drift` (left alone) are
fixed:
`bash/.bash_blog_functions`, `bin/.local/bin/{cairn-run-gate,claude-context-budget,monitor-subscribe,update-kitty}`,
`scripts/check-guidance-cite.sh`, `tests/vale/run-fixtures.sh`, and the 15 `tests/*.test.sh`
files the Anchors list. SC2164 takes `|| exit 1` (or the file's existing exit code for a failed
setup). An unused variable is removed only where nothing sources the file and reads it; otherwise
it is exported or silenced. A fix that would change what a script does is silenced on its line
with `# shellcheck disable=SC<n> # <reason>` and listed in the pull request (design standing answer
5). Class: `runner` (`cairn-run-gate`, `claude-context-budget`, `tests/**`). Acceptance:
`shellcheck -S warning` over the 22 files prints nothing; each silenced line is in the pull request
with its reason; every test the 22 files hold passes; the fast lane passes.

**T3. Split the two docs (40 min).** Outcome: each `##` section of the two docs moves word for word
into its own file, and each doc becomes a short index at its old path: its title, its opening
paragraphs, and one line for each topic giving the old section name, the new path, and what it
covers. A whole-file reference and a section-name reference (`bluefin-admin.md "Secrets"`) both
still find their text through the index. Files, under `claude/.claude/docs/bluefin-admin/`:
`software-tiers.md`, `command-map.md`, `tmp.md`, `calm-desktop.md`, `gsettings.md`,
`update-cadence.md`, `etc-drift.md`, `browsers.md`, `terminal-capture.md`, `selinux.md`,
`secrets.md`, `phone-checks.md`, `google-workspace.md`, `email.md`. Under
`claude/.claude/docs/cloudflare-estate/`: `api-tokens.md`, `authorization.md`, `installed.md`,
`regenerate.md`. Each starts with a `#` title from its section heading, keeps the section's lines
(the `host-ok` markers included), and demotes its headings by one level. The only wording change is
a cross-reference re-pointed to a path. Each reference in the Anchors list that names a section,
or names the whole file where one topic is meant, becomes the topic's path in the form
`check-claude-refs.py` resolves (`~/.claude/docs/bluefin-admin/<topic>.md`). The gate then checks
the ones in `.md` files under `claude/.claude`; the others are checked by this task's `git grep`
and an `ls` of each new path. `CLAUDE.md` stays at 120 lines or fewer; a re-pointed line is
rewrapped, or runs past 100 characters as ten of its lines already do, and never adds a line. Files: the two docs, the 18 topic files, and the referring files in the Anchors list, except
`check-drift` and those left alone. Class: `runner` (`.claude/skills/**`, `skills/**`);
`CLAUDE.md` and the docs are `ordinary`. Acceptance:

- `wc -c` prints under 9,000 for every topic file and each index (standing answer 8).
- A `python3 -I` check run from `$CLAUDE_JOB_DIR/tmp` reads each old doc from `git show
  origin/main:<path>` and reports every non-blank line present in the index or one topic file,
  except the heading lines and the re-pointed lines, which the pull request lists.
- `git grep -n -E 'bluefin-admin\.md|cloudflare-estate-inventory\.md'` over live files prints only
  whole-file references the index serves and the left-alone files the Anchors name (the three
  `BACKLOG.md` lines and the model-review diff among them); each is listed in the pull request.
- Every re-pointed path outside `claude/.claude/**/*.md` exists: one `ls` per path, from the
  worktree's `claude/.claude/docs/`.
- `bin/.local/bin/claude-context-budget claude/.claude/CLAUDE.md` passes; the fast lane passes.

**T4 is withdrawn.** It edited `check-drift:173`, an `auth-data` path. The line's reference,
`bluefin-admin.md "Secrets"`, still finds its text through T3's index, so nothing breaks. T5
carries the finding's exclusion and T11 its backlog item. The task numbers after it are unchanged.

**T5. The `shellcheck` leg (10 min).** Outcome: `scripts/check.sh` gains a leg named `shellcheck`
that runs `shellcheck -S warning` over the same file set as `check_bash_syntax`. It runs
`bin/.local/bin/check-drift` with `--exclude=SC2140` and every other file with no exclusion, and a
comment on that line gives the reason: the fix is an edit to an `auth-data` script, filed in the
backlog. Its claim is the `shebang-bash` content test T1 defines, with no path regex. A finding
fails the leg and its output names the file and code. `command -v shellcheck` failing fails the leg with one line naming the binary, never skips
it. `tests/check-lanes.test.sh` gains the case that a bash script change selects the leg. Files:
`scripts/check.sh`, `tests/check-lanes.test.sh`. Class: `runner`. Acceptance: `bash scripts/check.sh
--leg shellcheck` passes on the branch; with `PATH` set to a scratch directory lacking
`shellcheck` (and holding links to `git` and `bash`), the leg fails and names the binary; `git
diff origin/main --stat -- bin/.local/bin/check-drift` prints nothing; the fast lane passes. The
exclusion is proved in a scratch `git clone` of the worktree under `$CLAUDE_JOB_DIR/tmp`, since
the leg lints `git ls-files` and never sees a loose copy. There, one tracked test script gains a
line that trips SC2140 and `check-drift` gains a bare `cd /tmp` (SC2164), both staged with `git
add`. `bash scripts/check.sh --leg shellcheck` then fails and reports SC2140 in the test script
and SC2164 in `check-drift`, and reports no SC2140 in `check-drift`. The clone is removed after.

**T6 and T9 are a pair** (disjoint files: T6 writes the plugin folder and the mise line, and T9
writes no repo file). Each goes to one subagent as T2 and T3 did. Each installs into its own
temporary npm prefix under `$CLAUDE_JOB_DIR/tmp` and runs a probe binary by its literal absolute
path, never a path held in a variable or a command substitution, since a pair's isolation refuses
a `node` run with a computed path. If the pair's isolation refuses a probe command, the pair stops
and reports the command, and the session runs that probe itself after the pair returns (standing
answer 11). After the pair the session merges both and runs the whole gate, as after T2 and T3.

**T6. The Svelte language server, probed (25 min).** Outcome, only if the probe passes (design
standing answer 3):

- `claude/.claude/skills/svelte-lsp/.claude-plugin/plugin.json` with `name` `svelte-lsp`, a
  `version`, a one-line `description`, and `"defaultEnabled": true`, so the skills-directory
  load does not rest on an unstated default. If `claude plugin validate` rejects the key, it goes
  and the pull request says so.
- `claude/.claude/skills/svelte-lsp/.lsp.json` with one server, `svelte`, holding only
  `command` (`svelteserver`), `args` (`["--stdio"]`), and `extensionToLanguage` (`{".svelte":
  "svelte"}`), since an unknown key fails validation.
- `mise/.config/mise/config.toml` gains `"npm:svelte-language-server" = "0.18"`, the tier manifest
  line for the binary the conducting session installs.

The probe: `npm install --prefix <tmp>/svelte-npm svelte-language-server@0.18.6`; a scratch
project under `$CLAUDE_JOB_DIR/tmp/svelte-probe` with `svelte@5` and `typescript` installed
locally, a `tsconfig.json`, and `x.svelte` whose `<script lang="ts">` assigns a string to a
`number` and uses `$state`. `claude plugin validate <worktree>/claude/.claude/skills/svelte-lsp`
passes. Then two runs from the scratch project, each its own Bash call with output saved: `PATH=<tmp>/svelte-npm/node_modules/.bin:$PATH
claude -p --model sonnet --plugin-dir <worktree>/claude/.claude/skills/svelte-lsp
--permission-mode acceptEdits --output-format stream-json --verbose "Append one blank line to
x.svelte, then quote verbatim any diagnostics the edit returned, or say none."`, and the same with
no `--plugin-dir` as the control. The probe passes when the plugin run's stream holds a diagnostic
for the type error and the control's does not. A run that answers with a false error for `$state`
(the server's bundled Svelte 4) fails the probe. Files: the two plugin files and the mise config.
Class: `runner` (`skills/**`); the mise config is `ordinary`. Acceptance: the pull request carries
both runs' diagnostic lines and the verdict; on a pass, `claude plugin validate` exits 0 and the
gate's tooling-sync lint passes with the folder present (standing answer 12); on a fail, none of the
three files changes and the pull request gives the reason.

**T7. Settings, Brewfile, the MCP pin, the cobra overlay, and the tooling doc (15 min).** Outcome:

- `claude/.claude/settings.json` gains exactly two lines in `enabledPlugins`:
  `"typescript-lsp@claude-plugins-official": true` and `"gopls-lsp@claude-plugins-official":
  true`. Nothing else in the file changes (standing answer 2).
- `bluefin/Brewfile` gains `brew "gopls"` after `brew "gofumpt"` (`:53`).
- `claude/.claude/tooling/mcp-servers.json`: `@playwright/mcp@latest` becomes
  `@playwright/mcp@0.0.85` (or the version check item 8 set), and its `_why` gains one sentence
  that the version is pinned and moves with the dependency sweep.
- `claude/.claude/docs/claude-tooling.md`: a "Layout" row for a local plugin (a folder under
  `~/.dotfiles/claude/.claude/skills/<name>/` holding `.claude-plugin/plugin.json`, stowed, loaded
  every session as `<name>@skills-dir`, manifest the folder itself, applied by stow), only if T6
  kept the server; and the `:149-151` plugin list names the two language-server plugins and, if
  kept, `svelte-lsp`.
- The `description` of `golang-spf13-cobra` in `claude/.claude/tooling/vendored-skills.json`
  equals the merged standards plugin's. The executor reads `gh api
  repos/glw907/standards/contents/plugins/standards/skills/golang-spf13-cobra/SKILL.md --jq
  .content` into `$CLAUDE_JOB_DIR/tmp/cobra.b64`, and a `python3 -I` check decodes it, reads the
  folded `description:` block, joins its lines with single spaces, and compares it with the
  overlay's `description`. The standards plan sets that file to the overlay's 484 characters, so
  equal is the expected case and nothing changes; the pull request says so. If they differ, the
  overlay takes the merged text, and the check passes on rerun.

Files: those four, and `vendored-skills.json` only on a difference. Class: `runner`
(`settings.json`, `tooling/**`); the Brewfile and doc are `ordinary`. Acceptance: `git diff
origin/main -- claude/.claude/settings.json` shows two added lines and nothing removed; `python3 -I
-m json.tool` parses the JSON files; the cobra check prints `equal` and the character count, which
is 500 or fewer; `bin/.local/bin/claude-tooling-sync lint --root .` passes; the fast lane passes.

**T8. The Go rule and a subagent rule probe (15 min).** Outcome: `claude/.claude/rules/go.md`,
new, with `paths:` as a block list holding `"**/*.go"`, a `#` heading, and two sentences: load
`standards:go-conventions` before writing or reviewing Go, and `standards:elm-conventions` before
Bubble Tea code. The probe, from `$CLAUDE_JOB_DIR/tmp/rule-probe` holding an empty `.vale.ini`,
uses the live `vale.md` rule, since `go.md` is not live until the merge: `claude -p --model
sonnet --output-format stream-json --verbose "Do not read any file yourself. Dispatch one
general-purpose subagent in the foreground with this task: read .vale.ini in the current
directory, then quote verbatim the first heading line of any rule or instruction text that loaded
with that file, or say none. Report its answer unchanged."` The dispatch is in the foreground
because a background one ends a `-p` run before it reports. The probe passes when the stream
holds a subagent dispatch whose result carries `# Vale in a repo on this workstation`; the
heading in the final answer alone does not pass it. The conducting session ran this prompt once
on 2026-11-11 without the stream: it returned that heading in 8 seconds. That run sets the time
to expect and does not stand as the probe, since nothing shows a subagent gave the answer. On a pass, the `CLAUDE.md` sentence at `:63-65` loses its
`standards:go-conventions` and `standards:elm-conventions` clauses and keeps the
`standards:tui-visual-verify` clause. On a miss, `CLAUDE.md` does not change, the rule still lands,
since a main session loads it (Pass 3's probe), and the pull request says the sentence stays
(standing answer 4 as this plan reads it, recorded in `## Decisions`). Files:
`claude/.claude/rules/go.md`, `claude/.claude/CLAUDE.md`. Class: `ordinary`. Acceptance: the probe's
answer line is in the pull request; `claude-context-budget` passes; the fast lane passes.

**T9. Measure the Playwright command-line tool against the server (15 min).** Outcome: a table in
the pull request and no repo file (design standing answer 6). A static page under
`$CLAUDE_JOB_DIR/tmp/pw/page.html` holds an `h1` and a button whose inline script writes a status
line. Both tools refuse a `file://` URL by default, so the page is served: `python3 -m
http.server <port> --bind 127.0.0.1` from the `pw` directory, as a background Bash task on a port
`ss -ltn` shows free, stopped after both runs. The task for both runs: open the page at
`http://127.0.0.1:<port>/page.html`, report the `h1` text, click the button, report the status
text. Run A: `claude -p --model sonnet --strict-mcp-config
--mcp-config <tmp>/pw/mcp.json --output-format stream-json --verbose`, where `mcp.json` holds one
`playwright` server running `npx -y @playwright/mcp@0.0.85 --headless --executable-path
/usr/bin/chromium-browser`. Run B: `npm install --prefix <tmp>/pw-npm @playwright/cli@0.1.24`,
then `claude -p` with `--strict-mcp-config` and no server, `PATH` holding the prefix's `.bin`, and
the task told to use `playwright-cli` headless against `/usr/bin/chromium-browser` (its `--help`
gives the flags). After run B, `playwright-cli close` ends the tool's headless daemon, which
otherwise lives an hour. Both stay headless, so no window opens. For each run the table gives the tool
calls, the bytes of tool results, the total tokens the stream reports, and whether both answers
are right. Class: `ordinary`. Acceptance: both stream files exist under `$CLAUDE_JOB_DIR/tmp/pw`
and are not empty, and the table is in the pull request, or the body names the exit status and the
last line of the run that failed; `ss -ltn` no longer shows the port, and `pgrep -f
playwright-cli` prints nothing.

**T10 is folded into T7.** The cobra overlay check has one deliverable and an expected result of
no change, and T7 already edits `tooling/**`. The task numbers around it are unchanged.

**T11. The adapter's fast lane, backlog, and STATUS (10 min).** Outcome:
`.claude/skills/dotfiles-pass/SKILL.md:27` reads that the fast lane is `bash scripts/gate.sh
--scope-changed`, which runs the legs a change touches plus the legs that always run, and that the
gate at close stays `bash scripts/gate.sh`; the "76 seconds" sentence goes. `BACKLOG.md`: #68 is
reworded without its `gate.sh --fresh` test part; #10, #63, and #8 gain `*(swept <the run's
date>)*` in place of the 2026-11-10 stamp; and one new item, filed as `standards:log-issue` lays
out, says that `check-drift:173` nests double quotes (SC2140), that the `shellcheck` leg excludes
the code for that file, and that the next pass to edit `check-drift` fixes the line and drops the
exclusion. `docs/STATUS.md` gains a short paragraph on what the
pass changed, written fresh, with nothing copied from the initiative record. Files: the adapter,
`BACKLOG.md`, `docs/STATUS.md`. Class: `runner` (`.claude/skills/**`). Acceptance: `git grep -n
'76 seconds' .claude/skills/dotfiles-pass` prints nothing; `bin/.local/bin/claude-context-budget
--skill-caps --root .` and `bin/.local/bin/claude-pass-load --check --root .` pass; `git diff
origin/main -- BACKLOG.md` shows #68's line changed and the new item added; the fast lane passes.

## Path

T0 5, T1 35, the T2 and T3 pair 40 (20 and 40), T5 10, the T6 and T9 pair 25 (25 and 15),
T7 15, T8 15, T11 10, close 21 (gate and scans 4, whole-branch review 7, one fix round 8,
gate again 2). Ten tasks. Raw path: 176 minutes. Scaled by 0.7: 123. T5 waits on T1 and T2,
since its leg must pass. T7 waits on T6's verdict for its doc row, and its cobra check reads the
standards merge that pre-flight item 1 confirms.

## Standing answers

The design's seven apply; 1 to 6 are restated where the executor meets them, and 7 is the
conducting session's. This plan adds 8 to 12.

1. **A task passes twice its estimate.** One line in the pull request's `## Decisions`, and the
   run goes on. Work past the 240-minute ceiling goes in the pull request body and to the
   conducting session in one line, and the executor waits.
2. **Auto mode refuses the `settings.json` edit.** The executor does not try another form or
   tool. It leaves the file, does the rest of T7, and puts the two exact lines in the pull request
   as a `[you]` step for the close packet.
3. **The Svelte probe fails.** The plugin folder and mise line stay out, and the pull request gives
   the reason with both runs' lines. A refused probe command is not a failure; standing answer 11
   holds.
4. **The subagent probe misses.** `go.md` lands, the `CLAUDE.md` sentence stays, and the pull
   request says so. The design's answer 4 named Pass 3's main-session check, which passed.
5. **A `shellcheck` fix would change behavior.** It is silenced on its line with the reason, and
   listed in the pull request.
6. **The Playwright tool is measured, not adopted.** T9 writes no repo file.
7. **A pilot whose measure does not move within its window** is reverted by the conducting
   session through a removal ("Conductor").
8. **A topic file reaches 9,000 bytes** (`api-tokens.md` starts at 8,629 before its title, and
   the review expects every file to land under the cap). It is split into two topic files, both
   listed in the index and the ledger, never trimmed. `api-tokens.md` splits before "The
   scheme:", so the second file holds the numbered list. `authorization.md` splits at the
   top-level bullet or paragraph break nearest its middle.
9. **Auto mode refuses a `CLAUDE.md` edit.** The executor does not retry in another form. In T3,
   the `CLAUDE.md` references keep their old form, which the index still serves, and the pull
   request carries the proposed lines in a collapsed block. In T8, the sentence stays and the pull
   request carries the cut. The close packet raises either.
10. **Auto mode refuses any other edit this plan names.** No retry in another form or tool. The
    refusal and its message go in the pull request, the conducting session gets one line, and the
    tasks that do not depend on it go on.
11. **A pair's isolation refuses a probe command.** The pair reports the command and stops; the
    session runs the probe itself after the pair returns, records the path cost in `## Decisions`,
    and does not try another form.
12. **`claude-tooling-sync lint` or another gate leg flags the `svelte-lsp` folder for lacking a
    `SKILL.md`.** That check learns to pass a folder holding `.claude-plugin/plugin.json`, with a
    test case, in T6's commit. If the leg is a guard script, the folder stays out and the pull
    request says why.

## Conductor

The conducting session is `conductor-workstation-refinement`, a fresh session (`sonnet`, `medium`) that
`start-claude-session` launches once Geoff's pre-launch choices are in. It conducts this pass and
the standards pass before it, from `workstation-refinement/plans/2026-11-11-stack-pilots-conductor-prompt.txt`.
`start-claude-session` planned both passes and stays the initiative's owner: the conductor
reports to it, and it reports to Geoff. The executor takes the conductor's cross-session messages as
instructions inside this plan and refuses any other session's. It never asks Geoff anything: a stop
goes in the pull request body and to the conducting session in one line, and it waits.

The conducting session's own steps: pre-flight and launch; landing the pull request with
`approval-queue land` when it carries no call for Geoff and no `## Before merge` step, with the
thinkpad-x1 step in the digest line, or else the close packet to Geoff and the merge after his
approve; the steps
under "Hosts"; filing the design's backlog items in poplar, cairn-cms, dubplate, ecxc-ski,
907-life, and aksailingclub-org with `standards:log-issue`, each committed locally and never
pushed on a site repo; filing the servers item for the Fastmail rollback, dated on or after
2026-11-21 with a decisions entry that Fastmail ended; reading the language-server measure 14 days
after the installs against the pre-flight figure; and reverting by removal a pilot whose measure
did not move (design standing answer 7).

## Close

After T11 the executor runs `bash scripts/gate.sh` (the whole gate), one `gitleaks git` scan of the
branch's commits, and `bin/.local/bin/claude-tooling-sync lint --root .`. `verify` reads the main
checkout and the live plugin list, so the conducting session runs it after the installs ("Hosts"
step 8). The executor dispatches one whole-branch `standards:diff-reviewer` (`model: "opus"`,
effort `medium`) against this plan and the design. It folds the findings in one fix round that
quotes each verbatim, and reruns the whole gate.

The pull request body opens with a `## Brief` per `~/.claude/docs/voice/approval-brief.md`, then
carries:

1. The lane timing table: each leg's seconds from the close's full run, the full gate's time
   against T0's, and the median of the pass's `--scope-changed` runs from `cairn-run-gate
   --records` for the branch and the pair worktrees, against 112 seconds (moved means under 60).
2. The leg list `CHECK_CHANGED_FILES=<path> bash scripts/check.sh --changed --plan` prints for
   three one-file changes: `claude/.claude/docs/bluefin-admin/secrets.md`,
   `bin/.local/bin/check-drift`, and `tests/check-drift-proton.test.sh`.
3. The section-to-file ledger for both docs: each old heading with its old line, and its new file
   and line, plus the re-pointed references.
4. The measures the pass can read: `shellcheck` findings (30 to 0 reported, with the silenced
   lines and the one excluded finding in `check-drift` named), the
   largest topic file's bytes against 33,342 and 21,124, the Svelte probe verdict, the subagent rule
   probe answer, the Playwright table, the cobra check, and the language-server before figure the
   conducting session gave.
5. `## Decisions`, with each judgment call and each standing answer used.
6. `## Before merge`, only if a `[you]` step from standing answer 2 or 9 exists.
7. `## After merge`: the steps under "Hosts".
8. The score: the price table rows and the `pass-score` comment, with gate and lock times from
   `cairn-run-gate --records <toplevel> <branch>`. The clock runs from the first execution commit
   to pull-request-ready.

The repo is public: no commit or pull request text names a person or copies from the initiative
record's tables. It marks the pull request ready and sends the conducting session one line naming
it, its head commit, and the gate's verdict. That ends its work.

## Hosts

pavilion gets the language servers, the Svelte plugin if kept, the pinned Playwright server, and
the Go rule. thinkpad-x1 gets the same through one `[you]` step. Neither host reboots, and no step
runs `check-drift`; `verify` reports any drift, and a drift line these steps did not cause is
reported, not fixed. After the merge the conducting session runs these on pavilion, each its own
command:

1. `git -C ~/.dotfiles pull --ff-only`. Check: `git -C ~/.dotfiles log -1 --oneline` names the
   merge.
2. `claude mcp get playwright`, read and recorded, then `claude mcp remove -s user playwright`.
3. `claude-tooling-sync apply`. Check: `claude mcp get playwright` shows `@playwright/mcp@0.0.85`
   and `--executable-path /usr/bin/chromium-browser`.
4. `brew install gopls`. Check: `command -v gopls` prints a path.
5. `mise install`, if T6 kept the server. Check: `command -v svelteserver` prints a mise path.
6. `claude plugin install typescript-lsp@claude-plugins-official`, then the same for
   `gopls-lsp@claude-plugins-official`, each its own command.
7. From `~/.dotfiles`: `stow -R claude`. Check: `ls -l ~/.claude/skills/svelte-lsp` is a link, if
   kept, and `ls ~/.claude/rules/go.md` exists.
8. `claude-tooling-sync verify` passes.
9. `claude plugin list` shows `typescript-lsp`, `gopls-lsp`, and, if kept, `svelte-lsp@skills-dir`
   enabled. If `svelte-lsp` is missing or disabled, the session reports it in the merge digest and
   removes the folder and the mise line as a direct change.
10. The end-to-end check, each from a scratch directory under `$CLAUDE_JOB_DIR/tmp`: a TypeScript
    project with `a.ts` exporting `area` and `b.ts` calling it, and `claude -p --model sonnet
    --output-format stream-json --verbose "Use the LSP tool to find where area, called in b.ts, is
    defined. Give the file and line."`; the stream shows an `LSP` tool call and the answer names
    `a.ts`. The same for Go with a `go.mod` and two files in one package. If kept, the Svelte check
    of T6 runs again without `--plugin-dir` and reports the diagnostic.
11. From a scratch directory holding `x.go`: `claude -p --model sonnet "Read x.go, then quote
    verbatim the first heading line of any rule text that loaded with it, or say none."` answers
    `go.md`'s heading.
12. `claude stop <id>` for `dotfiles-refinement-4`, then `git worktree remove` and `git branch -d`
    for this pass's worktree and branch, no force flag.

thinkpad-x1 takes the change through one `[you]` step, in the merge digest or the close packet,
run there in Ptyxis:

```bash
git -C ~/.dotfiles pull --ff-only && cd ~/.dotfiles && stow -R claude && brew install gopls && mise install && { claude mcp remove -s user playwright || true; } && claude-tooling-sync apply && claude plugin install typescript-lsp@claude-plugins-official && claude plugin install gopls-lsp@claude-plugins-official && claude-tooling-sync verify
```

Check: `verify` ends clean, `command -v gopls typescript-language-server` prints two paths, and
`claude plugin list` shows both language-server plugins (and `svelte-lsp@skills-dir` if kept)
enabled.
