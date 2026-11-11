Initiative: workstation-refinement

# Pass 1: fixes and settings (workstation)

- Design: section "Pass 1: fixes and settings" of `2026-11-10-workstation-refinement-plan.md`
  (approved by Geoff 2026-11-10, D3 included). Evidence: `../research/2026-11-10-audit.md`.
- Repo: `~/.dotfiles` (GitHub `glw907/workstation`), adapter `dotfiles-pass`. Push target
  `glw907/workstation`. One branch, one PR, one close packet.
- Class: `auth-data` (T5 only); every other task is `runner`. The adapter's path map puts
  `bin/.local/bin/claude-secret-guard`, `bin/.local/bin/fastmail-password`, and `secrets/**` in
  `auth-data`. That is the map's class, not a raise. T5 writes its failing test first, and
  `standards:diff-reviewer` reads its commit (`pass-core` "Gates").
- Executor: `dotfiles-refinement-1`, `sonnet` at `medium`, launched by `conductor-dotfiles` from
  the `~/.dotfiles` main checkout. Prompt: `2026-11-10-pass-1-workstation-plan-prompt.txt`. The
  name puts this plan beside it as the prompt's `.md` sibling, which is how `claude-launch-guard`
  finds a plan outside `docs/plans/`.
- Conductor prompt: `2026-11-10-pass-1-workstation-plan-conductor-prompt.txt`.
- Path estimate: **175 minutes**. Recent workstation passes (pass-report, 2026-10-10 to
  2026-11-10, n=14) ran a median 72.5 actual path minutes (p90 160) at a median 0.3 of their
  plan. This pass has about twice the median pass's tasks, so its estimate sits just above the
  p90 actual, and each task's minutes are set at the measured pace, not the old planned pace.
  The path ceiling is 350 minutes. Per D2, a task past twice its estimate writes a line in the PR
  and does not stop.
- The design carried no path estimate and no backlog sweep, so both were made here. That is a
  design-stage planning miss, recorded in the PR's `## Planning misses`. Neither holds the
  launch: the folds land only through the merge Geoff approves, and every other verdict goes to
  him in the close packet as a proposal.
- Order with Pass 2: Pass 1 launches first. Pass 2b (the workstation half of Pass 2) branches
  after this PR merges, because both edit `claude/.claude/settings.json` (Pass 2 planner,
  2026-11-10).
- Planner's record worktree: the Pass 2 planner held the record's shared worktree, so this plan
  was written in a worktree of its own, `.claude/worktrees/workstation-refinement-pass-1` on the
  local branch `workstation-refinement-pass-1`, cut from `workstation-refinement`. Never push
  either branch.

## Pre-flight

1. **Launch hold (check, no Geoff step).** `claude agents --json` lists no session named
   `cairn-cms-setup-tooling*` or `conductor-cairn-cms` whose `status` (read with `.get`) is
   `busy`. The planner's launch prompt sets this hold. A merge to the workstation main checkout
   is live at once for every session on the machine, so the conductor applies the same check
   again before the merge and before any commit it lands on `main`. While one is busy, the
   conductor subscribes with `SendMessage` `notify_when_idle: true` to each busy one and
   re-checks on each notice. Waiting costs no turns, so the hold has no ceiling. At planning time
   `cairn-cms-setup-tooling-3b` was busy.
2. **Checkout (check).** `git -C ~/.dotfiles fetch origin`; the main checkout is on `main`;
   `git -C ~/.dotfiles rev-list --count HEAD..origin/main` prints 0;
   `git -C ~/.dotfiles check-ignore -q .claude/worktrees/x` succeeds.
3. **Sign-in (check).** Every `claude -p` probe tonight printed "this sign-in can end at any time
   from now until 2026-11-14". It does not hold the launch. Standing answer in "Stops".

No Geoff step holds the launch. The close packet carries these `[you]` steps, none of them before
the merge:

- `[you]` Sign in to the Cloudflare plugin's server, the deprecated connector's successor, first,
  so Cloudflare access has no gap: in an interactive session run `/mcp`, pick
  `plugin:cloudflare:cloudflare`, and authenticate. Check: `claude mcp list` shows
  `plugin:cloudflare:cloudflare: https://mcp.cloudflare.com/mcp` connected.
- `[you]` Then remove the Google Calendar, Google Drive, Gmail, and Cloudflare Developer Platform
  connectors in claude.ai settings (Connectors). Check: `claude mcp list` shows no `claude.ai`
  row for any of the four.
- `[you]` After the merge, from a plain terminal on pavilion, run the steps that write Claude's
  settings and that auto mode refused or was never probed on. The command deletes the two
  redundant deny rules (the one tracked edit the probe refused), deletes the retired key from the
  live file (`claude-tooling-sync apply` never deletes a key), and uninstalls the four plugins at
  user scope. It starts with a pull, so it works before or after the conductor's steps:

  ```bash
  cd ~/.dotfiles && git pull --ff-only \
    && sed -i -e '/^      "Bash(imapsync)",$/d' -e '/^      "Bash(clasp delete-script)",$/d' claude/.claude/settings.json \
    && git commit -m "Drop two deny rules their wildcard forms already cover" claude/.claude/settings.json \
    && git push && claude-tooling-sync apply \
    && jq 'del(.skipDangerousModePermissionPrompt)' ~/.claude/settings.json > ~/.claude/settings.json.new \
    && mv ~/.claude/settings.json.new ~/.claude/settings.json \
    && for p in code-review code-simplifier skill-creator superpowers; do claude plugin uninstall -s user "$p@claude-plugins-official"; done
  ```

  Check: `grep -c -E '"Bash\((imapsync|clasp delete-script)\)"' claude/.claude/settings.json`
  prints 0; `jq 'has("skipDangerousModePermissionPrompt")' ~/.claude/settings.json` prints
  `false`; `claude plugin list --json` shows none of the four at user scope. Poplar enables the
  same four at project scope in its tracked settings. That is a poplar item, listed in the PR as
  found and not done.

Permissions checked: every task's writes were read against auto mode and probed in two real
`claude --bg --model sonnet --effort medium` sessions on 2026-11-10, each editing a scratch
worktree of this repo from a launch prompt that cited this plan. They applied edits to
`claude/.claude/settings.json` (a new top-level key, an added allow rule, two deleted allow
rules, a deleted `autoMode.allow` entry, a hook `timeout`, a deleted top-level key, a deleted
`enabledPlugins` line), `claude/.claude/CLAUDE.md`, `pass-core`, `claude-tail-guard`,
`unattended-work-guards.md`, and a `git rm` of `fastmail-password`. They refused one edit, a
deleted `permissions.deny` entry, as [Self-Modification]. That edit, the live-file key deletion,
and the plugin uninstalls are Geoff's after-merge command above. No task reads a credential or
writes a store. The conductor's after-merge `claude mcp add -s local` and `claude-tooling-sync
apply` ran unrefused from this background planning session. The probes were main-loop
sessions, not worktree-isolated pair subagents, so a pair's refused edit takes the standing
answer in "Stops". The plan carries no new public surface beyond the allow rules T6 lists.

Reviewed: one `standards:plan-reviewer` mechanics read, saved beside this plan as
`2026-11-10-pass-1-workstation-review-mechanics.md` and folded by the planner. Geoff accepted
D4 on 2026-11-10 ("one plan review" for `runner` and `auth-data`), so the skill's three-lens set
for `auth-data` does not run.

## Rows already done, or moved

- Permissions row 1, the stale one-off rules in the initiatives clone's local settings: done on
  Geoff's word. `~/Projects/initiatives/.claude/settings.local.json` holds one narrow `stow`
  rule.
- "Rerun `claude auto-mode critique` until it reports": done at planning. The default model
  printed "No critique was generated"; `--model claude-opus-5-5` reported. The output is in
  `../research/2026-11-10-auto-mode-critique.md`, as input to Pass 2's merge binding and Pass
  3's auto-mode work.
- The approval-queue reminder row: Pass 2a carries it as its T10 (Pass 2 planner, 2026-11-10).
  Nothing is filed in the approval-queue backlog. Moving the row out of Pass 1 was the design
  session's call, reported to Geoff, not his ruling.
- The `vhs-cli-demos` removal moves to Pass 3's `standards` pass. The skill lives in the
  `glw907/standards` plugin tree (`plugins/standards/skills/vhs-cli-demos`, manifest `home:
  standards`), and a workstation-only edit would leave the manifest and the plugin out of step.
- Every other row stands: each was checked against `origin/main` at `c253f4d`, after #221 and
  #223 merged, and none is done. #221 left `modelSettings` untracked and Fable at `effortLevel:
  "high"` in the live file.

## Removals ride the PR

The design calls each removal a direct change, and the brief says to land each per `pass-core`
"Direct changes" after the PR opens. None meets that section's bar, so each rides the PR, as the
section itself says ("A finding past the one sentence makes it a pass"). In the order they land:

1. Fastmail (T5 and T8): `fastmail-password` is an `auth-data` path, and its allow rule is a rule
   change in `settings.json`. The script reads `~/.config/fastmail/fastmail-jmap-token.age`,
   which no longer exists.
2. `claude-wf-guard` (T7): `claude/.claude/docs/unattended-work-guards.md:20` still names it, so
   the delete edits a guard procedure, and that file is one T7 rewrites anyway.
3. `ratchet.py` (T8): it is a shared protocol. `claude-tooling-sync` and
   `scripts/check-claude-refs.py` each emit a `ratchet-report`, so its removal changes gate legs.
4. Superpowers and the three plugins (T6, T7, T8): `enabledPlugins` is a settings change, and the
   `pass-core` sentence sits in lines T7 rewrites.
5. `daisyui-blueprint` (T8): a `tooling/` manifest change plus post-merge commands.
6. Connectors: Geoff's claude.ai step (Pre-flight).
7. `vhs-cli-demos`: moved to Pass 3 (above).

## Mechanisms probed on 2026-11-10

| Mechanism | Probe | Result |
|---|---|---|
| A PreToolUse hook's `updatedInput` with no `permissionDecision` in auto mode | `claude -p --permission-mode auto --model sonnet` with a scratch hook stripping `\| tail -1` from `python3 -c '...' \| tail -1` | The rewritten command ran, both lines printed. The hooks page warns that auto mode "can deny the changed call", so T2 keeps a fallback |
| The same with `"allow"` | same, `permissionDecision: "allow"` | Ran. Not used: an allow would skip the classifier for whatever string the gate runs |
| An allow rule against a leading `VAR=` | `--permission-mode dontAsk`, rule `Bash(cairn-run-gate --records *)` | The bare form ran; `CAIRN_GATE_LANE=light cairn-run-gate --records ...` was denied |
| A rule that spells the prefix | rule `Bash(CAIRN_GATE_LANE=light cairn-run-gate --receipt *)` | The prefixed command ran |
| An exact rule with a quoted string | `--permission-mode dontAsk`, rule `Bash(CAIRN_GATE_LANE=light cairn-run-gate 'npm run check')`, a fake `cairn-run-gate` on `PATH` | The exact command ran; `... 'npm run check; echo pwned'` was denied |
| A hook `if` on a compound command | `"if": "Bash(gh pr create *)"` | Fired on `cd /tmp && gh pr create --help >/dev/null && echo x`; silent on `cd /tmp && echo x` |
| A Sonnet compaction window | `modelSettings.claude-sonnet-5-5.autoCompactWindow: 200000`, `claude -p --model sonnet --debug-file` | `effectiveWindow=180000`, against `980000` with no setting; the saved `effortLevel` applied too |
| A local-scope MCP server in a worktree | `claude mcp add -s local` in a scratch repo, `claude mcp get` from its `.claude/worktrees/wt` | Listed in both |
| `settings.json` edits by a background executor | two `claude --bg` probes (Pre-flight) | All applied except a deny-rule deletion |
| golangci-lint's lock message | `strings` on golangci-lint 2.15.0 | `parallel golangci-lint is running` |
| `notify_when_idle` | the `SendMessage` tool schema | One-shot, main conversation only, this machine; "the notice says the subscription expired" if the target never idles |
| `claude-tooling-sync apply` | source, `apply_settings` | Writes `{**live, **tracked}`: a key deleted from the tracked file stays in the live file |

## Tasks

Each task commits once at the end, runs `bash scripts/gate.sh` with the Bash tool's
`timeout: 600000` (re-issued on exit 75), and writes `.pass-task-clock` at its start. Pairs run as
two `isolation: "worktree"` subagents (`sonnet`, `medium`) per `pass-core` "Pairs", each with the
`description` `refinement-1 task <n>`, and run git as plain calls from their worktree. The
session merges both, runs the gate, and pushes.

`bash scripts/gate.sh` calls the stowed `cairn-run-gate` on `PATH`, the main checkout's copy, so
none of T1's changes govern this pass's gate runs. The golangci-lint lock is per user and
shared with other repos' gates. A red whose log holds `parallel golangci-lint is running` is a
contention red, not a code red: the session reruns it with `bash scripts/gate.sh --fresh` once T1
has merged into the session branch, and before that with `bash scripts/check.sh` run directly
for that one rerun. A pair subagent hands such a rerun back to the session. Neither counts as a
red, and the PR lists each.

### T0. STATUS (session, 5 min, ordinary)

`docs/STATUS.md` gains a "Workstation refinement" section that replaces the stale "Conductor"
section: the pass, the record path, and the next action. The file is 61 lines today, so the edit
trims it to 60 or fewer. First push opens the draft PR.

### T1. Gate wrapper (pair A, 35 min, runner)

Files: `bin/.local/bin/cairn-run-gate`, `tests/cairn-run-gate.test.sh`, `scripts/gate.sh`.

1. The detached run exports `CAIRN_RUN_GATE_ACTIVE=<its pid>` into the gate's environment. A
   call whose `CAIRN_RUN_GATE_ACTIVE` names a live process that is an ancestor of the call (a
   walk up `PPid` in `/proc/<pid>/status`) runs `bash -c "$gate"` in the foreground, prints its
   output, exits with its status, and takes no lock, state, record, or receipt. Any other value
   queues as today, so a top-level call can't skip the lane lock or the memory scope by setting
   the variable. `--records` and `--receipt` are unchanged.
2. A run that exits non-zero with `parallel golangci-lint is running` in its log keeps no state
   for replay and writes no receipt. The call prints one line saying another repo's lint held the
   lock and that a re-issue reruns it. The run record still writes `exit`.
3. Before it queues, a call whose git toplevel has `web/package.json` and no `web/node_modules`
   prints `cairn-run-gate: web/node_modules is missing; run npm ci --prefix web, then re-issue`
   and exits 2.
4. A finished run prints the `gate exit:` line with its log path. A zero exit prints no log
   tail; a non-zero exit prints the last 40 lines. Today every finish prints 60.
5. `scripts/gate.sh` passes `--fresh` through to `cairn-run-gate` and refuses any other argument
   with a usage line and exit 2.

Acceptance: one new case per item in `tests/cairn-run-gate.test.sh`, each failing on `c253f4d`.
The file unsets `CAIRN_RUN_GATE_ACTIVE` beside its `unset CAIRN_GATE_LANE`, since the gate runs
this suite inside a detached run that now exports the marker; each case that needs the marker
sets it per call. `CAIRN_RUN_GATE_ACTIVE=$$ bash tests/cairn-run-gate.test.sh` passes.
(1) With a fake holder on the lane lock (`flock` on `$TMPDIR/cairn-gate-$(id -u)/machine-light.lock`)
and `CAIRN_GATE_WAIT=5`, a call whose marker is the test shell's pid returns `ok` within 5
seconds, and a call whose marker is a dead pid queues and exits 75. (2) A gate string that
prints the lock message and exits 1, re-issued, runs again (a counter file shows 2 runs). (3) A
toplevel with `web/package.json` only exits 2 with that line and starts no run. (4) An exit-0 run
prints no `--- last` line, and an exit-1 run prints at most 40 log lines. (5) `gate.sh --bogus`
exits 2. Every existing case still passes.

### T2. Tail guard (pair A, 25 min, runner)

Files: `bin/.local/bin/claude-tail-guard`, `tests/test_claude_tail_guard.py`.

1. A stage of `cairn-run-gate --records`, `cairn-run-gate --receipt`, or a `scripts/(check|gate).sh`
   call with `--dry-run` is not guarded.
2. When the whole command is one pipeline, a guarded first stage followed only by `tail` or `head`
   stages (`cmd | tail -5`, `cmd 2>&1 | head -40`), the hook exits 0 with
   `hookSpecificOutput` holding `hookEventName: "PreToolUse"` and `updatedInput` set to the full
   `tool_input` with only `command` replaced, and no `permissionDecision`. The hooks page says
   `updatedInput` "Replaces the entire input object, so include unchanged fields alongside
   modified ones"; a bare `{"command": ...}` would drop the call's `timeout: 600000`. The new
   command is a slice of the raw string, an end-anchored strip of the trailing `| tail` and
   `| head` stages, never a `shlex.join` of tokens, which would rewrite `2>&1` and `"$X"`. A
   command whose trailing stages don't strip cleanly that way takes the deny path. Every other
   guarded pipe still exits 2 with the current message.

Acceptance: `test_allowed` gains the three read-only forms. A new test feeds
`cairn-run-gate 'npm run check' 2>&1 | tail -5` with `timeout` and `description` in its input,
and asserts exit 0, an `updatedInput.command` of `cairn-run-gate 'npm run check' 2>&1` byte for
byte, both other fields unchanged, and the event name. A second feeds a double-quoted `"$X"`
argument and asserts it survives byte for byte. `test_denied` keeps
`echo x && cairn-run-gate 'y' | tail -3`. Each new case fails on `c253f4d`.

### T3. Prose hooks (pair B, 20 min, runner)

Files: `claude/.claude/skills/writing-voice/evals/tellgrader/internal/posthook/` (Go; invoke
`standards:go-conventions` first), `bin/.local/bin/vale-hook`, `tests/test_vale_hook.py`.

1. `posthook.Run` returns `""` when no finding is kept, whatever the warning count. Warnings still
   print beside a finding.
2. `vale-hook` reports error-tier findings only. A save with only warnings or suggestions prints
   nothing and exits 0.

Acceptance: a posthook test with a warning-only fixture expects `""`; a `test_vale_hook.py` case
with a warning-only report expects empty stdout and exit 0. Both fail on `c253f4d`.
`posthook_test.go`'s `TestRunWarnsOnChangedLineOnly` uses a warning-only fixture that expects
output, so it gains a finding beside its warnings and keeps its changed-line assertion. The gate's
`tellgrader go check` leg passes.

### T4. Clock stop and SessionStart script (pair B, 15 min, runner)

Files: `bin/.local/bin/claude-clock-stop`, `tests/claude-clock-stop.test.sh`,
`claude/.claude/gather-dotfiles.sh`, `tests/gather-dotfiles-initiatives.test.sh`.

1. `claude-clock-stop` prints its stop line once per task: it records the report under
   `${XDG_STATE_HOME:-$HOME/.local/state}/claude-clock-stop/`, keyed on the worktree root, task,
   and start, and prints nothing for that key again. Nothing new lands in the worktree.
2. `gather-dotfiles.sh` drops the "Shell Environment" block and its `redact` helper, keeping the
   host line and the initiatives block.

Acceptance: a clock-stop case, with `XDG_STATE_HOME` pointed at a fixture directory, runs the
hook twice past the threshold and gets one line, then a new `start=` gets a line again; a
gather-dotfiles case asserts no `## Shell Environment` in the output. Both fail on `c253f4d`.
The assertions at `tests/gather-dotfiles-initiatives.test.sh:44,50,100` that check the removed
block go.

### T5. Secret guard, Fastmail script, registry line (session, 15 min, auth-data)

Files: `bin/.local/bin/claude-secret-guard`, `tests/test_claude_secret_guard.py`,
`bin/.local/bin/fastmail-password` (deleted), `secrets/registry.md` (one line).

1. Failing test first: a case asserting the block message's first sentence after the finding
   names the fixture marker (`secret-guard-allow` on the line, for a known-fake value). Commit
   nothing until it fails on `c253f4d`.
2. The message leads with that marker, then the age-store sentence. Patterns, `ALLOW`, and exit
   codes do not change.
3. `git rm bin/.local/bin/fastmail-password`.
4. `secrets/registry.md:561` says the Blueprint server's entry is cairn-cms's local scope, not
   user scope (wording only, for T8's move).

Acceptance: the new case passes; every existing secret-guard case passes unchanged; a token-shaped
write is still refused (an existing case). Then `standards:diff-reviewer` (task scope, Opus from
frontmatter) reads the commit in the background while T6 runs, since their files are disjoint.
On `fix`, the session applies the findings as quoted, reruns the reviewer once, and goes on.
`escalate`, or a `fix` that comes back after its fix, stops the line.

### T6. Settings (session, 30 min, runner)

File: `claude/.claude/settings.json`. One commit.

1. `permissions.allow`, delete the dead rules: `Bash(chromium:*)` (no `chromium` binary; the
   browser is `chromium-browser`); `Bash(gh repo create glw907/standards --public *)` (the repo
   exists); `Bash(gh repo create glw907/cairn-cms-e2e --public *)` and
   `Bash(gh repo delete glw907/cairn-cms-e2e --yes)` (no repo and no reference in cairn-cms);
   both `gh api --method POST repos/glw907/{cairn-cms,standards}/rulesets *` rules (the rulesets
   exist); the `servers/.claude/worktrees/claude-mailbox/scripts/tech-mail-probe.sh *` rule (that
   worktree is gone); the `secret-set.sh` and `secret-receive` rules naming
   `.claude/worktrees/self-hosting-*` and `/run/user/1000/self-hosting/*` (neither exists); and the
   mail-cutover one-offs, finished on 2026-10-22 per the servers cutover log:
   `scripts/imap-sweep.sh rehearse *`, `scripts/imap-sweep.sh rehearse-clean`,
   `scripts/vandelay-run.sh *`, `brew install stalwartlabs/tap/vandelay`,
   `scripts/mx-switch.sh prepare`, `scripts/mx-switch.sh ward`, `scripts/mx-switch.sh fastmail`,
   `scripts/import-window.sh status`, `scripts/import-window.sh *`, and the four `sqlite3` rules.
   That is 22.
2. `permissions.allow`, delete the rules that a rule's `*` form already covers ("A `*` at the end, with a
   space before it, also matches the bare command", permissions page): `Bash(voipms-sms inbox)`,
   `Bash(scripts/tech-mail.sh)`, `Bash(/var/home/glw907/Projects/servers/scripts/tech-mail.sh)`,
   `Bash(scripts/claude-mail.sh)`, `Bash(/var/home/glw907/Projects/servers/scripts/claude-mail.sh)`,
   `Bash(infra/provision.sh --apply)`, `Bash(scripts/restore-drill.sh)`, and
   `Bash(ssh -o BatchMode=yes geoff@ward.907.life sudo stalwart-jmap *)` (inside
   `Bash(ssh -o BatchMode=yes geoff@ward.907.life *)`). That is 8. The `claude-mail.sh` `*` rules
   stay, since the servers claude-mailbox pass will build that script.
3. Delete the bare `WebFetch` allow rule.
4. Add exact gate rules, with no `*` inside a quoted gate string, since `cairn-run-gate` runs
   that string as shell: `Bash(bash scripts/gate.sh)`, `Bash(bash scripts/gate.sh --fresh)`,
   `Bash(bash scripts/gate.sh --scope-changed)`, `Bash(cairn-run-gate --records *)`,
   `Bash(cairn-run-gate --receipt *)`, `Bash(CAIRN_GATE_LANE=light cairn-run-gate 'npm run check')`
   (the site gate, `site-pass`), and `Bash(CAIRN_GATE_LANE=light cairn-run-gate 'make -C tool check')`
   (cairn-cms's `tool` gate, `cairn-pass`). These seven are the whole list. The other cairn-cms
   legs carry a range or a file list, so they get no rule. A prefixed rule must spell the
   prefix: an allow rule does not match past an unknown `VAR=`, and an exact quoted rule matches
   only its exact string (probes).
5. `autoMode.allow`, delete two finished-work entries: the approval-packets plan entry (that
   initiative is `done`) and "The 907.life mail cutover from Fastmail to ward" (done 2026-10-22).
   The `theme-garden-passes` pair stays: its text says the initiative's G2 close removes both
   lines through `add-theme-garden-grant.py --remove`, which expects both. Every entry about
   merges stays.
6. `autoMode.environment`, delete the three lines that copy a default word for word: "Internal
   sharing / snippet hosting", "Sensitive remote targets", "Protected IaC scopes" (indices 2, 5,
   6 today; `claude auto-mode defaults` holds the same strings).
7. `hooks.SessionStart`: `"timeout": 10` on the `gather-dotfiles.sh` hook (the command default is
   600 seconds, hooks page).
8. Delete `skipDangerousModePermissionPrompt`.
9. Track `"model": "fable"` and `modelSettings`: `claude-opus-5-5`, `claude-fable-5-2`, and
   `claude-sonnet-5-5` each at `"autoCompactWindow": 200000`, and `claude-fable-5-2` at
   `"effortLevel": "medium"` (D3).
10. `enabledPlugins`: delete `code-review@claude-plugins-official`,
    `code-simplifier@claude-plugins-official`, `skill-creator@claude-plugins-official`, and
    `superpowers@claude-plugins-official`. Built-ins cover each: `/code-review`, `/simplify`, and
    `anthropic-skills:skill-creator`.

Acceptance: `jq empty` parses the file; a `python3 -I` check run from the job's tmp directory
asserts each listed rule absent, each new rule present, the two entries absent, and
`modelSettings` as given; `claude-tooling-sync lint --root .` passes; the gate passes. A refused edit takes the standing answer in "Stops".

### T7. Rules text and the workflow guard (pair C, 25 min, runner)

Files: `claude/.claude/CLAUDE.md`, `claude/.claude/skills/pass-core/SKILL.md`,
`claude/.claude/docs/unattended-work-guards.md`, `bin/.local/bin/claude-wf-guard` (deleted).

1. CLAUDE.md "Initiative-scoped sessions" becomes "Pass-scoped sessions": one session per pass or
   hand-over, with its state in the repo's STATUS so a fresh session picks it up; close the
   session when its pass or hand-over lands; prefer dispatching reads that span several files
   (folds backlog #65).
2. CLAUDE.md "Claude Code Agent Usage": every dispatch names a model and an effort, Sonnet for
   reads, searches, and mechanical edits, and Opus for judgment (design, review, a contested
   call).
3. CLAUDE.md "Multi-agent workflows": the guards sentence adds that a session that only waits arms
   none of them.
4. `pass-core` "Models": the conductor runs on `sonnet` at `medium` (D3); the "Execute" step 1
   launch line says `--model sonnet`.
5. `pass-core` "Conductor": its first act is no `/loop` wake-up, and it never watches with the
   Monitor tool. It waits on each executor with `SendMessage` `notify_when_idle: true` (one-shot,
   so it re-subscribes after each notice), and on a notice it reads the executor's STATUS line and
   PR. The sentence on reading `claude agents --json --all` with `.get` goes with the Monitor.
6. `pass-core`: delete "`superpowers:writing-plans` is never invoked".
7. `unattended-work-guards.md` "A wake-up that does not depend on the API link": the `/loop`
   wake-up is for a working session (an executor, a workflow run). A session that only waits, on
   an `approval-queue packet` call or an idle notice, arms no wake-up and no Monitor, because the
   command's exit or the notice wakes it.
8. Delete `claude-wf-guard`, and cut the sentence at `unattended-work-guards.md:20` that names it
   (folds backlog #3). The procedure around it stays.

Acceptance: `rg -n 'claude-wf-guard|superpowers:writing-plans' claude/ bin/` finds nothing (it
finds both on `c253f4d`); `claude-context-budget` passes on CLAUDE.md (a gate leg). Prose: the
Vale and tellgrader hooks run on each edit.

### T8. Removals: ratchet, Fastmail references, Blueprint, plugin docs (pair C, 40 min, runner)

Files: `claude/.claude/tooling/ratchet.py`, `claude/.claude/tooling/ratchet-baseline.json`,
`tests/test_ratchet.py` (all deleted), `scripts/check.sh`, `scripts/githooks/pre-commit`,
`bin/.local/bin/claude-tooling-sync`, `scripts/check-claude-refs.py`, their tests,
`bluefin/flatpaks.txt`, `bluefin/bootstrap.sh`, `bluefin/SECOND-WORKSTATION.md`,
`.claude/skills/dotfiles-pass/SKILL.md`, `claude/.claude/tooling/mcp-servers.json`,
`claude/.claude/docs/claude-tooling.md`.

1. The ratchet goes and its checks stay. The baseline has been empty since 2026-10-11, so each
   tool's `ratchet-report` becomes a plain check that prints each violation and exits 1 on any:
   `check-claude-refs.py`'s three checks, and `claude-tooling-sync`'s `description-cap` and
   `fork-skill` checks inside its `lint`. `check.sh` runs the new `check-claude-refs.py` leg in
   place of `ratchet.py check`, and `pre-commit` keeps only gitleaks.
   `SECOND-WORKSTATION.md:353` loses its ratchet clause. `tests/test_ratchet.py` holds the only
   tests that the pre-commit hook blocks a staged secret and fails closed without gitleaks
   (`test_h1_staged_secret_with_clean_baseline_fails`, `test_h3_gitleaks_absent_fails_closed`).
   Both move, cut to the gitleaks path, to a new `tests/test_pre_commit.py` before the file goes.
2. Fastmail: drop `com.fastmail.Fastmail` from `bluefin/flatpaks.txt`; the bootstrap checklist
   (`bootstrap.sh:470-473`) and `SECOND-WORKSTATION.md:376-378` name ward (GNOME Online Accounts
   for Calendar and Contacts on `mail.907.life`, Hylki over JMAP at `https://mail.907.life`) in
   place of Fastmail; drop `fastmail-password` from the `dotfiles-pass` path map.
3. Blueprint: delete the `daisyui-blueprint` entry from `mcp-servers.json`; `claude-tooling.md`
   says the server lives at local scope in the cairn-cms checkout (reachable from its
   worktrees, probe), and the standing site-admin audit runs from that checkout.
4. `claude-tooling.md` "Superpowers" and "Plugins" lines say the four plugins are gone and name
   the built-ins that replaced them.
5. `SECOND-WORKSTATION.md` "Changes to carry to thinkpad-x1" gains a dated entry listing what
   `workstation-sync` does not carry (see "Hosts"), the Cloudflare plugin sign-in among them,
   since that sign-in is per host.

Acceptance: a planted dead `~/.dotfiles/nope` span in a scratch copy fails the new
`check-claude-refs.py` leg, and a skill description over the cap fails `claude-tooling-sync lint`
(test cases in `tests/test_check_claude_refs.py` and `tests/test_claude_tooling_sync.py`);
`tests/test_pre_commit.py` passes and its secret case fails with the hook's gitleaks step
removed; `rg -n 'ratchet' scripts/ bin/ claude/.claude/tooling/` finds nothing;
`rg -n -i fastmail bluefin/` finds only `SECOND-WORKSTATION.md:87` (a retired token's history)
and `Brewfile:35` (the Vandelay comment); the gate passes.

### T9. Close (session, 30 min)

1. One whole-branch `standards:diff-reviewer` (Opus from frontmatter) against the design and this
   plan, loading `standards:python-conventions` for `*.py` and `standards:go-conventions` for
   `*.go`. T5's security read is that review's `auth-data` bar on T5's commit. One batched fix
   chain quotes each finding verbatim. No delta review follows unless the review finds a
   blocker; the session's diff read and the gate check the chain, and Low findings are filed.
2. Backlog: #3, #40, and #65 move to `## Done` with the commit that closed each. No other
   backlog edit; the packet carries the rest (see "Backlog sweep").
3. On the final head: the gate, then `gitleaks git` over the branch history. `claude-tooling-sync
   verify` reads the main checkout and the live file, so it runs after the merge ("After
   merge" step 6), not here.
4. The disk dry run, read-only, saved to
   `~/.local/state/workstation-refinement/pass-1-disk-dry-run.md`. For each worktree of
   `~/Projects/cairn-cms` and `~/Projects/phonebook` (not the main checkouts): path, branch,
   merged into `origin/main` (ancestor, or a merged PR for the head branch), dirty
   (`git status --porcelain`), live process (`pgrep -f "<path>/"`, the trailing slash so a
   sibling's name doesn't match), and size (`du -sh`, run as a background Bash task over about
   159 GB). Nothing is removed.
5. The PR body opens with `## Brief`, then what landed, `## Decisions`, `## Planning misses`,
   `## After merge`, and the score with its `pass-score` line. It describes each change and its
   reason in one sentence, cites this plan by path, and copies none of the record's tables or its
   unfixed findings on permissions and guards. The repo is public.
6. The executor reports PR-ready in STATUS and ends. The conductor sends the packet.

## After merge (the conductor, on pavilion)

In order, each checked:

1. `git -C ~/.dotfiles pull --ff-only` (per `pass-core` "Close"). The "no live session" test
   skips the conductor's own row; any other session with `cwd` in the main checkout means
   waiting on its idle notice first. Then `stow -R bin` (the deleted scripts leave dangling
   links) and `claude-tooling-sync apply`.
2. `claude mcp remove -s user daisyui-blueprint`, then from `~/Projects/cairn-cms`
   `claude mcp add -s local daisyui-blueprint -- daisyui-blueprint-mcp`. Check: `claude mcp get
   daisyui-blueprint` from a cairn-cms worktree shows local scope.
3. `make -C ~/.dotfiles/claude/.claude/skills/writing-voice/evals/tellgrader install`.
4. `flatpak uninstall -y com.fastmail.Fastmail`. Check: `flatpak list --app` lacks it.
5. On Geoff's approval of the disk ask, for each row he approved that the dry run marked merged,
   clean, and with no live process, recheck `git -C <worktree> status --porcelain` (empty) and
   `pgrep -f "<worktree>/"` (no match) and run `git -C <repo> worktree remove <worktree>`. A row
   that fails a recheck is skipped and listed in STATUS.
6. `claude-tooling-sync verify`. Before Geoff's after-merge command runs, it may report the live
   key and the user-scope plugins; that is expected, and the STATUS line says so.

Geoff's after-merge command (Pre-flight) carries the live-file key deletion, the plugin
uninstalls, and the deny-rule commit. A refused conductor step goes in the hand-over STATUS with
its command, the conductor runs `notify-send -u normal`, and it goes on with the rest.

## Hosts

- `pavilion`: every change, at merge and the steps above.
- `thinkpad-x1`: `workstation-sync` carries the stow links and `claude-tooling-sync apply` on its
  daily timer. It does not carry steps 2 to 4, Geoff's live-file and plugin lines, or the
  Cloudflare plugin sign-in, so T8's `SECOND-WORKSTATION.md` entry lists them for Geoff's next
  session on the laptop. Until then the laptop's `check-drift` flags the Fastmail flatpak and
  the user-scope `daisyui-blueprint`; those lines are expected and need no cleanup run.

## Stops and standing answers

- A settings edit refused in T6: leave it out, append the exact edit to the close packet's
  after-merge `[you]` command, list it in `## Decisions`, and go on.
- T2's rewrite denied in a live call ("a hook changed this call's input after auto mode reviewed
  it"): T2 keeps the deny path for that shape, and the PR records it.
- A red from a removal leftover (the dead-reference or lint leg): fix forward in the task.
- A pair subagent's edit refused by auto mode: the pair commits what it has and hands the task
  back, and the session applies the rest.
- A contention red from the golangci-lint lock: the rerun in the "Tasks" preamble.
- A launch-hold session still busy: the conductor waits on its idle notice and launches after.
- The sign-in ends mid-run: work is committed per task, and no session can take a turn to say
  so. Geoff sees the stopped sessions in `claude agents`, renews the sign-in
  (`claude auth login`), and the conductor relaunches `dotfiles-refinement-1` with its name,
  merging the branch first.
- A task past twice its estimate: one line in the PR (D2), and the task goes on. Only the
  350-minute path ceiling stops the run.
- Escalation: any one row of T2, T3, T4, T7 item 3, or T8 items 1 and 3 may be escalated in the PR
  without breaking the pass's outcome. T1, T5, T6 items 1 to 9, and T7 items 1, 2, 4, 5, and 7
  may not, since D3 and the gate fixes are the pass.

## Backlog sweep (scoped and full, 2026-11-10, read-only Opus agent at `c253f4d`)

A full sweep was due: 16 open items carried no `swept` stamp from the last 90 days.

Scoped, folds (closed by the pass): #3 claude-wf-guard alarm (T7, the script goes); #40 gate
allow rules from an isolated worktree (T6 item 4, the rules and the prefix probe); #65 narrow
"prefer dispatching reads" (T7 item 1).

Scoped, the sweep proposed fold and the planner overruled to keep: #9 release the lid-switch hold
and #27 job-state checks after `claude --bg`. Each adds a step to `pass-core` sections that Pass
3 cuts to 1,500 words, a cost the design never priced. Both go to Pass 3's design.

Scoped, other verdicts, for the close packet: #1 reword (the ratchet half goes with T8, and the
22 pytest failures on Homebrew Python 3.15 remain); keep #8, #10, #12, #20, #23, #25, #29, #38,
#44, #47, #50, #57, #63.

Full sweep, for the close packet as a triage list: keep (defer) #67, #51, #59, #60, #61, #62,
#66, #54, #55, #56, #53; reword (defer) #58, since `mail-tend`'s cited lines moved to `:67, 95`;
done (drop) #64, since `spec-plan-review/SKILL.md:54-55` now saves a review beside its plan.
#57, #63, and #65 appear in the scoped list.

## Decisions

- Removals ride the PR (see that section).
- The gate allow rules are exact strings. A `Bash(cairn-run-gate *)` rule would let any quoted
  string run without classifier review, because `cairn-run-gate` hands the string to `bash -c`.
  The exact rules leave a smaller residual: a session that edits `scripts/gate.sh`,
  `scripts/check.sh`, or a `package.json` script can then run it unreviewed through its rule. The
  packet states that.
- The launch hold comes from the planner's launch prompt, and the conductor applies it again at
  the merge, where the live-checkout hazard is.
- Settings writes that auto mode refused or that no probe covered are Geoff's one after-merge
  command, not conductor steps with a refusal path, so no refusal turns into a wait on him.
- The four plugins go at user scope only. Poplar's tracked project settings enable them too, and
  that rides poplar's next pass, listed in the PR as found and not done.
- The tail-guard rewrite returns no `permissionDecision`. With `"allow"` the classifier would
  never see the command.
- A third finished-work auto-mode entry, `theme-garden-passes`, stays for its initiative's G2
  close, which removes it with a script (T6 item 5).
- Blueprint moves to local scope, not a committed `.mcp.json`, because cairn-cms is public and
  the launcher is this workstation's. Local scope reaches the repo's worktrees (probe). It
  narrows the 2026-09-13 reach ("every project"), which the 2026-11-10 approval of this move
  supersedes; the site-admin audit runs from the cairn-cms checkout.
- One plan review, per D4.
