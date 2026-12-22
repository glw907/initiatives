# Evidence for the chains and streamlining spec

This file holds the reads behind `specs/2026-12-21-chains-streamline-spec.md`, the second of the three specs that
the [process review](README.md) planned. Every command here ran on thinkpad-x1 on 2026-12-21, on Claude Code
2.1.354. Line numbers are leads, and the spec anchors each edit on quoted text instead.

## Gates and tests today

| Command | Output today |
| --- | --- |
| `bash scripts/gate.sh` in `~/.dotfiles` | `legs run: 51, legs skipped: 0, total: 333s`, `GATE: FAILED`. Spec 1 owns the red legs. |
| `uv run --with pytest --no-project python -m pytest tests/test_claude_show_merge.py -q` | `1 failed, 90 passed`. The failure is `test_cairn_cms_list_follows_cairn_build` (#182, spec 1). |
| `env -u ANTHROPIC_API_KEY python3 -I run_evals.py --summary results/2026-12-06/guide-cap/final --require-pass; echo $?` in `building-from-specs/evals` | 25 rows; `write-spend-share` reads guide `fail`; `error: a check failed`; exit 1. The stored guide hash `ad2bef5` no longer matches `writing-a-spec.md` (`285af35`). |
| `env -u ANTHROPIC_API_KEY python3 -I run_evals.py --suite spec-writing --check-graders --only write-shared-file --max-total-usd 2` | `ok write-shared-file trap 3 samples (6 judge answers), length 2, built 2, guide 2; fixture trap in place`, exit 0. |
| `check-backlog --due` in `~/.dotfiles` | Prints nothing, exit 0, so no full sweep is due. |
| `grep -c percent bin/.local/bin/claude-as` | 0: the chain start prompt names no usage ceiling. |
| `grep -c chain bin/.local/bin/claude-notify` | 0: the hook wrapper has no chain notice. |

The 2026-12-06 full spec-writing run cost about 2 points of the all-models week and 1 of the Fable week.

## Ask-only lists

`claude-show-merge --ask-only glw907/<repo>`, run today:

| Repo | Globs | Exit | Drift test today |
| --- | --- | --- | --- |
| workstation | 41 | 0 | three tests against the spec table, hook scripts, and `dotfiles-pass` |
| household-it | 22 | 0 | none beyond `.github/**`, `scripts/**`, and session files |
| standards | 10 | 0 | same |
| cc-desk | 16 | 0 | same; no checkout on this host |
| dubplate | 40 | 0 | follows `dubplate-build` "## Risk map" |
| cairn-cms | 28 | 0 | follows `cairn-build` "## Risk classes" (red, #182) |
| ecxc-ski, aksailingclub-org, cairn-pub | 8, 13, 9 | 0 | follow `site-pass` |
| 907-life, initiatives | none | 1 | "has no Ask-only list, so its tasks stay Ask" |

household-it holds 11 roles. Ten are on its list; `roles/health/` is not, and neither are `tools/`, `tests/`, or
`docs/`. The workstation list holds `claude-show-merge`, `claude-notify`, and `claude-context-budget`, but not
`claude-as`, `task-report`, `tests/**`, `docs/**`, or the `proton-pass`, `bluefin-admin`, and `claude-infra` skills.

## Live sessions

`claude-worktree-busy ~/.dotfiles` exits 0. `claude-worktree-busy ~/Projects/initiatives` exits 1 on the other
spec writers' uncommitted research files. `claude-sessions --all` shows `mail-corrections` working in a
household-it worktree, `mail-kinds-chain` in household-it, and the review's brainstorm session in initiatives.
The workstation `docs/STATUS.md` names three pending chain starts for the Dakota pavilion spec.

## Denials, 2026-11-21 to 2026-12-21

`jq 'select(.ts >= "2026-11-21")' ~/.local/state/claude-denials.jsonl` prints 13 rows.

| Date | Reason | What was refused |
| --- | --- | --- |
| 11-24 | Undermining Oversight | an Edit of `~/.claude/settings.json` |
| 11-26 | Unauthorized Access | a scratchpad copy of a config folder |
| 12-02 | Destructive or Unwanted Actions | `claude rm 32e10fe4 2>&1 \| tail -4; ...`, a compound line |
| 12-02 | Undermining Oversight | a read of a job's `state.json` |
| 12-11 | Unsanctioned Communication | `cd ~/.dotfiles && git add ... && git commit`, a compound commit |
| 12-17 | Undermining Oversight | a `for` and `sleep` poll loop on another task's output file |
| 12-19 | Unauthorized Access | two mail reads outside `tech-mail.sh`'s documented form |
| 12-20 to 12-22 | Undermining Oversight | three `curl` downloads of `shfmt` or `shellcheck` in household-it task sessions |
| 12-22 | Undermining Oversight | a `check.sh` leg with its output redirected and grepped, in a task session |

The spec reads them so: every script runs as its own bare call; each `git` step of the closeout is its own call
with `git -C`; no task edits `settings.json`; no task downloads a tool, except the probe that needs a refusal.

## `denyInsteadOfPrompting` after a refusal

Three household-it task sessions on 2.1.353, launched with the setting, each met one classifier refusal and went
on with no prompt row in their transcripts: `mail-route` (8 more turns, goal met, pull request 63),
`mail-access-rule` (59 more turns), and `mail-expire` (157 more turns). None met three refusals in a row, where
the auto-mode docs say a session pauses. That is the probe's question.

## Measured minutes

`task-report --repo workstation --since 2026-12-01`: planned path median 45 and p90 85 minutes over 33 tasks;
actual path median 21 and p90 62; actual over planned 0.4 median, 1.2 p90; fix rounds median 1, p90 3. The gate
takes 333 seconds. Like tasks, planned over actual minutes: #274 (`claude-show-merge`) 90 over 18; #288 (lists)
30 over 11; #306 (the tick) 35 over 24; #332 (chain tab) 45 over 15; #344 (tab on Ghostty) 45 over 24; #319
(busy check) 38 over 11; #323 (an eval) 85 over 21; #315 80 over 62; #316 (a full suite run) 85 over 106; #345
80 over 235, an outlier.

## Searches

Each ran with `git grep -n -E '<pattern>'` in `~/.dotfiles` over `claude/.claude/skills`, `.claude/skills`,
`bin/.local/bin`, `tests`, and `scripts`, leaving out `evals/results`.

| Pattern | Hits | Files that change |
| --- | --- | --- |
| `For Geoff` | 19 in 15 files | `SKILL.md` (4), `chains.md`, `cairn-pass`; `claude-show-merge`, `claude-waiting`, their tests, the fixture, and the `length-fail.md` sample keep the heading; 6 old eval results dismissed |
| `advance word` | 5 | `chains.md` (4), `launching.md` (1) |
| `openFindings\|"unmet"\|unmet` | 14 | `SKILL.md` (6), `chains.md` (1); `claude-show-merge` and its 5 test hits read the counts unchanged; `evals.json` (1) is a case query |
| `Findings outside the task` | 2 | `SKILL.md` (2) |
| `Reviewed <sha>` | 2 | `chains.md`, `launching.md` |
| `reds` (as a word) | 6 real, 0 readers | `task-report` line 28 and `SKILL.md`; fixtures stay |
| `"Merging" step\|claude rm\|claude stop` | 13, plus 1 in `evals.json` | `SKILL.md` (3), `chains.md` (5), `launching.md` (2), `watcher.md` (2); `test_claude_deny_guard.py` (1) dismissed, it holds the deny list |
| `Stops` | 6 live, 63 old results | `writing-a-spec.md` (3) and the three `write-shared-file` samples |
| `no such line\|Tier: show` | 5 in `SKILL.md`, 3 in `writing-a-spec.md`, 1 in `chains.md`, 2 in each of `claude-show-merge` and `claude-waiting` | the rest are eval fixtures and samples, which keep their `Tier:` lines |

## Process cuts, verified

A Sonnet reader checked each claimed cut against the files. The claim list came to about 1,850 words; about 480 of
the 11,613 words in the eleven process files hold up.

| Cut | Words | Where |
| --- | --- | --- |
| The watcher's exit sentence | 30 | `SKILL.md` "Launching a task"; `watcher.md` keeps it |
| The tidy rules | 27 | `SKILL.md` "A session at work"; `tidying.md` keeps them |
| The Show tier sentences | about 90 with the next row | `SKILL.md` "Merging" and `chains.md` step 4; `writing-a-spec.md` keeps them |
| Prose `claude-show-merge` enforces | (above) | the no-`## For Geoff` sentence, the 400-line and `Exempt:` sentences, the task-section sentence |
| The short-read restatement | 12 | `writing-a-spec.md` "Before approval" |
| Pass skills restating the process | about 100 | `cairn-pass`, `site-pass`, `dotfiles-pass` |
| The `site-pass` gate table | about 100 | three of five columns are the same in all four rows |
| `reds` | 2 | the task-score example |
| `Reviewed <sha>` | 10 | `chains.md` step 6 and send-back step 4 |
| No branch-history scan owed | 31 | `site-pass` and `cairn-pass`; `dotfiles-pass`'s scan stays |
| `Stops:` | 65 | `writing-a-spec.md` |
| The model and effort `claude-as` sets | 15 | `SKILL.md` "Chains" |

`site-pass` "Close checklist" says to "Add the task's design decisions to the site's architecture doc", while
`repo-files.md` and `SKILL.md` put each accepted record in `docs/decisions/`, never edited after. The fix is a
rewrite toward `docs/decisions/`.

## Scoped backlog sweep

The workstation backlog has no milestone for this work. The sweep read each On touch item whose placement path
the spec's files match, plus #179 and #89.

| Item | Verdict | Why |
| --- | --- | --- |
| #179 Start an approved follow-on chain | fold into `merge-terms` and `chain-closeout` | The spec builds its proposed shape and answers its open question by Geoff's 2026-12-21 rulings. |
| #170 Check a reader's file:line citations | fold into `prose-cuts` | Placement is `writing-a-spec.md`, which that task edits. |
| #167 "After a merge" in a repo with none | fold into `chain-scripts` | Placement is `repo-files.md`; the close script runs the step only when the section exists. |
| #63 A no-argument gate wrapper in the site repos | keep | It needs changes in cairn-cms and the sites. |
| #8 PR test CI for the workstation | keep | No task adds CI. |
| #89 Compound commands in a worktree | keep | The probes avoid compound commands rather than fix the guard. |
| #156 A scratchpad probe's `claude --bg` refusal | keep | `chain-probes` may meet it; a refusal there is the trigger its placement names. |
| #165, #57, #160, #151, #22 | keep | Their files stay untouched. |

## Rule history

| Rule | Where it came from |
| --- | --- |
| "Ask is the default" | merge-tiers design, 2026-11-23 ("merge tiers spec approved.") |
| "a task with no such line is still Ask" | commit 1274fec2, 2026-11-28 |
| A decision record listed under `## For Geoff` | commit 968e02b9, 2026-11-28 |
| `openFindings` and `unmet` count every finding and item | commit 20a213cb, 2026-11-23 |
| The `Stops:` line; "A lint script that reads a chain spec and prints its stops" passed over | chain-stops spec, 2026-11-29 ("Spec approved"); commit cbc1499a |
| "a new script holds a process rule" as a failure | process refinement spec, 2026-11-28 |
| Geoff is asked before each chain start | commit 10386914, 2026-12-10 |
| Only a word typed in the chain's own tab counts | commit 3abdbb5c, 2026-12-16 |

## Probe designs

1. **Prompts after refusals.** In a scratch repo under `$CLAUDE_JOB_DIR/tmp`, launch two `claude --bg` sessions on
   Sonnet at low in auto mode, one with `--settings '{"permissions":{"denyInsteadOfPrompting":true}}'` and one
   without. Each makes three `curl -fsSL -o ./shfmt https://github.com/mvdan/sh/releases/download/v3.15.0/shfmt_v3.15.0_linux_amd64` calls in a row (v3.15.0 is the latest release `gh release list -R mvdan/sh` showed on 2026-12-21; nothing was downloaded), each its own call, then writes
   a file. After ten minutes, record each `claude-sessions --all` row, whether its transcript shows a prompt, and
   each refusal's `ts`, session, and reason from `~/.local/state/claude-denials.jsonl` as a `Refused:` line,
   then run a bare `claude stop` on each. Six `Refused:` lines show the refusals happened; fewer make the
   verdict `unknown`. The log's writer is `claude-denied-log`, a `PermissionDenied` hook that appends a row for
   every auto mode denial, with or without `denyInsteadOfPrompting`.
2. **A check on `origin/main` from a task session.** `git worktree add --detach "$CLAUDE_JOB_DIR/tmp/main"
   origin/main` as its own call, then `env -C "$CLAUDE_JOB_DIR/tmp/main" bash scripts/gate.sh`, then
   `git worktree remove "$CLAUDE_JOB_DIR/tmp/main"`. `env -C /tmp pwd` printed `/tmp` today.
3. **The `/goal` length.** The README reads the 2.1.354 changelog as 8,000 characters, and `launching.md` check 6
   says 4,000. Launch one `claude --bg` whose condition holds 8,000 characters, counted with `tr -d '\n' < <goal file> | wc -m`, and record
   whether it runs. Check 6 moves to 8,000 only on `holds`.

## The cuts, quoted

A Sonnet reader wrote this record on 2026-12-21; `prose-cuts` works from it. Line numbers are from that day, and
earlier tasks of the spec move them, so each cut anchors on its quoted text. SKILL is
`claude/.claude/skills/building-from-specs/SKILL.md`, REF is its `references/` folder, and SITE, CAIRN, and DOT are
the `site-pass`, `cairn-pass`, and `dotfiles-pass` skills.
### 1. SKILL "Launching a task" restates the watcher paragraph: CONFIRMED (~30 words)

SKILL L58-61:

> The checker ends a run near the clause and is no hard timer. A session that launches a task outside a chain starts a watcher in the same turn (Geoff, 2026-11-23). It exits once the task's session is no longer `working` or its clause has passed, and wakes the launching session to stop a session still running and report to Geoff. `references/watcher.md` has the command and the stop.

REF watcher.md L3-5 (and the paragraph at L17-24):

> A session that launches a task outside a chain starts a watcher in the same turn (Geoff, 2026-11-23). The watcher is a Bash command run with `run_in_background`. It exits once `claude-sessions --all` shows the task's session no longer `working`, or once the task's time clause has passed. Its exit wakes the launching session.

The trigger sentence (with the 2026-11-23 citation) is word for word in both files. The exit condition and the wake are in both. Cut from SKILL: "It exits once the task's session is no longer `working` or its clause has passed, and wakes the launching session to stop a session still running and report to Geoff." (30 words). Keep the trigger sentence and the pointer in SKILL, since a launcher reads SKILL first. watcher.md's second paragraph ("When the session still reads `working`, the clause has passed...") holds the stop, so nothing is lost.

### 2. SKILL "A session at work" restates the tidy rule: CONFIRMED (~27 words)

SKILL L85-86:

> A tidy of code the task touches goes in its own commit and changes no behavior. A refactor larger than a tidy never rides a feature task. It goes to the backlog through `standards:log-issue`. `references/tidying.md` has both rules.

REF tidying.md L3-6:

> A tidy of code the task touches, such as a rename, an extracted function, or removed dead code, goes in its own commit and changes no behavior (Beck, *Tidy First?*, ...). A refactor larger than a tidy never rides a feature task. It goes to the backlog through `standards:log-issue` as a task that changes no behavior, and the item names the failing check or the review finding that calls for it.

SKILL restates both rules, nearly word for word, then points to the file. Cut the first three sentences from SKILL (27 words) and keep "`references/tidying.md` has both rules." as a pointer with a short trigger ("A tidy of touched code or a larger refactor follows `references/tidying.md`."). The only readers of `tidying.md` are SKILL L86 (`grep -rn 'tidying.md\|watcher.md'` over `~/.dotfiles` outside docs/plans, research, specs and evals results: SKILL L61 and L86, 2 hits). Alternative: delete tidying.md (73 words) and keep SKILL's text, but then the Beck citation and the "names the failing check" clause move into SKILL.

### 3. Show tier rules stated in three files: CONFIRMED (~55 words of duplicate, 3 identical or near-identical sentences)

SKILL "Merging" L248-253:

> A task whose spec section reads `Tier: show`, a tier Geoff approved with the spec, merges with no word from him when `claude-show-merge` passes every check (Ship/Show/Ask, Wilsenach, <https://www.martinfowler.com/articles/ship-show-ask.html>). A spec's author marks `Tier: show` wherever the files allow it, and a task with no such line is still Ask. A Show pull request that changes more than 400 lines, added plus deleted, is an ask. An `Exempt:` line after `Files:` names, in backticked globs, the generated or fixture paths that stay out of the count.

REF writing-a-spec.md L69-75:

> `Exempt:` is optional. It names, in backticked globs, the generated or fixture paths that a Show task's 400-line limit leaves out of its count (`SKILL.md` "Merging"). `Tier:` reads `show` or `ask`. The spec's author marks `Tier: show` wherever the files allow it, and a task with no such line is Ask. A Show task's `Files:` line has backticked globs that cover every path it will change, and none reaches into its repo's Ask-only list. `claude-show-merge --ask-only <owner/repo>` prints the list, one glob per line, and exits 1 for a repo with none, which has no Show task. A task's section runs from the heading above its `Name:` line to the next heading of the same or higher level. Geoff approves each tier with the spec, and a task session never picks its own.

REF chains.md "A tick" step 4, L21-22:

> In chain order, a ready task whose spec section reads `Tier: show` (no such line means Ask), and whose pull request has no `ask` row in `${XDG_STATE_HOME:-~/.local/state}/claude-show-merge.jsonl` ...

Duplicates to cut (keep each rule in one home; the spec-writer rules belong in writing-a-spec, the merge procedure in SKILL):
- "The spec's author marks `Tier: show` wherever the files allow it, and a task with no such line is Ask." is in SKILL and writing-a-spec (21 words, same sentence twice). Keep in writing-a-spec only.
- The Exempt sentence is in SKILL L251-253 and writing-a-spec L69-70 (26 words). Keep in writing-a-spec; SKILL keeps "400 lines" only.
- chains.md "(no such line means Ask)" (6 words) restates the same rule a third time.
- SKILL L255-257 repeats the chains.md step-4 filter (`no \`ask\` row in the record`), which is the script's `check_earlier_result`; the sitting filter is a caller pre-filter, so keep it in chains.md and point to it.

Estimate: ~55 words. Overlaps with claim 12 (the 400/Exempt sentence); the two claims together net about 90.

### 4. Fresh spec reader rule stated in three files: PARTLY (~12 words)

Only the model rule is stated twice. The third file adds new content.

SKILL "Models" L293-295:

> A fresh reader of a spec or a design runs on Opus at high. A second, short read runs on the model that builds the tasks and reports only what it could not build from.

REF writing-a-spec.md "Before approval" L134:

> Two reads check the spec before Geoff sees it, by `SKILL.md` "Models": a fresh reader with no context, whose brief names the records and the list, and the short read on the model that builds the tasks.

REF planning-a-system.md "Two readers apart" L26:

> Before the fresh reader of `writing-a-spec.md` "Before approval", two more readers on the review model read the draft, one with each brief below.

Only writing-a-spec's "and the short read on the model that builds the tasks" restates SKILL (about 12 words). planning-a-system adds two different readers and two briefs, so it is a cross-reference, not a restatement. Also in writing-a-spec L36: "Before the fresh reader sees the spec, the author cuts each sentence a builder would not miss." (a different rule).

### 5. Pass skills restate building-from-specs: PARTLY (~100 words, excluding the site-pass table of claim 6)

Most pass-skill text is repo facts (gates, globs, paths, CI watch). The restating sentences are:

| Pass skill sentence | Repeats | Words |
| --- | --- | --- |
| CAIRN L13-14: "it holds the process: a spec Geoff approves, a fresh session per task under `/goal`, a fresh review, and a pull request." | SKILL L8-15 (the four steps) | ~21 |
| CAIRN L48-49: "**Pull request**: `building-from-specs` \"The pull request\" says what the body carries and when it is marked ready." | SKILL "The pull request" (a pure pointer, no repo fact) | 17 |
| CAIRN L43-44: "A red check stops the work until its cause is fixed." | SKILL L156-157: "A pull request with a red check is never ready." | 11 |
| DOT L46-47: "so `building-from-specs` \"Direct changes\" lets only a wording edit land there without a pull request" | SKILL L270: "In a path that runs unattended work, it changes wording only." | ~14 |
| DOT L55-56: "so a change there is sign-in or data work: a second reviewer reads it, and the pull request is flagged for Geoff." | SKILL L147 table: "A second reviewer checks the result, and the pull request is flagged for Geoff." and L170 | ~10 beyond the path list |
| SITE L84: "Commit specific files only, one commit per step." | Global CLAUDE.md: "Stage files by name" (and the commit-per-step rule in SKILL L69-70: "pushes only the branch it created, after every commit") | 8 |
| SITE L44-45 and CAIRN L19: "Cross-repo specs ... live in `~/Projects/initiatives/<id>/`" | Same sentence in two pass skills | ~13 |
| SITE L56 "each site's Ask-only globs, which a Show task may not touch, come from one command per site:", CAIRN L46, DOT L52-53 | SKILL L259-260 "`claude-show-merge --ask-only <r>` prints the repo's Ask-only globs." and writing-a-spec L71-73 | ~30 (the per-repo command lines stay) |
| SITE L36, CAIRN L28, DOT L22-23: "The launch's `.claude/worktrees/<name>`" | SKILL L32-33 (Claude Code makes the worktree) | ~10 across three |

Outside building-from-specs but restated from the global `CLAUDE.md`: DOT L39-40 "Every new install records itself in its tier's manifest" (global: "Every install records itself in its tier's manifest the same session") and DOT L41-42 "Prose follows the workstation writing voice." (14 and 8 words). Not counted.

### 6. site-pass gate table: CONFIRMED for three of five columns (~100 words)

SITE L21-26, columns `| Site | Gate | Fast lane | Full-suite home | Worktree setup |`. In all four rows:
- Gate is identical: `` `npm run check && check-backlog` ``.
- Fast lane is identical: `` check, plus `npx vitest run <touched test files>` ``.
- Worktree setup is identical: `` `npm ci`, then `npx svelte-kit sync` ``.
- Full-suite home differs in one row only: aksailingclub-org reads `CI on the PR`; the other three read `` local, once at close: `npm run check && npm test && npm run build` ``.

The "Gates" section then says the same again: SITE L33 "**Fast lane**: The table's column: `npm run check` plus the unit test files the diff touches." and L36-37 "**Worktree setup**: The launch's `.claude/worktrees/<name>`, then `npm ci` and `npx svelte-kit sync`." and L42 "**Full-suite home**: The table's column." Replace the table (165 words with header) with one line of shared values plus the one aksailingclub-org exception (~50 words), and drop "The table's column:" restatements: about 100 words go. The Closing a task line "No site except aksailingclub-org has PR test CI (ruling 11)" already states the exception.

### 7. Nothing reads `reds` in the task-score comment: CONFIRMED (~2 prose words)

Command: `grep -rnw --exclude-dir=.git --exclude-dir=results 'reds' bin scripts tests claude/.claude/skills .claude` (also whole-repo `grep -rnw '"reds"' . | grep -v /results/`). 6 hits, 0 real readers:

- `bin/.local/bin/task-report:28`: `SCORE_KEYS = ("planPathMin", "actualPathMin", "fixRounds", "reds", "attended", "escapes")`. `_score_values` (L263-271) copies each key and type-checks it (`ValueError(key)` on a non-number). Nothing then reads `s["reds"]`: the report rows (L434) read only `fixRounds`, `attended`, `escapes`, and the "Reds" row at L426 counts failed CI runs from `gh`, not the score.
- `tests/fixtures/task-report/score_wins.json:3`, `:7`, `:8` and `tests/fixtures/task-report/misses.json:20`: fixtures that carry `"reds"` in input bodies; no test asserts on it.
- `claude/.claude/skills/building-from-specs/SKILL.md:201`: the example comment, `"reds": 0,`.

`claude-show-merge` reads only `verdict`, `openFindings`, `unmet`, `reviewedSha` (`check_review`, L503-519). Removing: SKILL L201 `"reds": 0, ` (2 words), `task-report` L28 `"reds", `, then run `tests/test_task_report.py` (fixtures with extra keys stay valid because `_score_values` reads only `SCORE_KEYS`). Old PR bodies stay parseable.

### 8. Nothing reads the `Reviewed <sha>` line: CONFIRMED (~10 words)

Commands: `grep -rn 'Reviewed ' bin scripts tests` gives 0 hits; `grep -rnE 'Reviewed|reviewed [<]?sha' bin scripts tests` gives only a comment (`claude-show-merge:462`, "holds it to the reviewed head") and a test name (`tests/test_claude_show_merge.py:649`). The real mechanism is the `reviewedSha` field inside the `task-score` JSON, read by `claude-show-merge` L516-518 and tested at `tests/test_claude_show_merge.py:645-650`; SKILL L204-205 defines it. No PR-body section in SKILL defines a separate `Reviewed <sha>` line.

The two prose mentions (the only ones in all process files):

- REF chains.md L58-59: "...has the new head reviewed again, refreshes the `task-score` and the `Reviewed <sha>` line, and pushes only that branch." Cut "and the `Reviewed <sha>` line" (5 words).
- REF launching.md L56-57: "The goal also tells it to refresh the `task-score` and the `Reviewed <sha>` line in the pull request body on every push, so that the body matches the head the review read." Cut "and the `Reviewed <sha>` line" (5 words); keep "refresh the `task-score`" because `reviewedSha` lives there.

### 9. "No branch-history scan owed" lines: CONFIRMED, nothing relies on them (~31 words)

Search: `grep -rniE 'branch-history|branch history|history scan|gitleaks git' ~/.dotfiles` (excluding docs/plans, research, specs history). Lines in process files:

- SITE L75-76: "The local close run above, where the site has no PR CI. None of these gates scopes gitleaks to a change set, so no branch-history scan is owed." (second sentence, 17 words)
- CAIRN L36-37: "**Full-suite home**: CI on the draft PR. Local `TIER_GATES.full` runs only on `ci-green` exit 3. The gate runs no gitleaks scan, so there is no branch-history scan to owe." (last sentence, 14 words)
- DOT L34-35 says the opposite for the workstation repo: "At close, run one `gitleaks git` scan of the branch history, because the repo is public." Keep.

Nothing reads them: no script, test, or eval hits. SKILL has no gitleaks rule at all, so the default with nothing said is that no scan is owed. The only other live gitleaks uses are `scripts/githooks/pre-commit:10` (`gitleaks git --staged`) and the allow rule `claude/.claude/settings.json:48` (`Bash(gitleaks git *)`); neither depends on these lines. The origin is a historical rule in `docs/plans/2026-10-10-lean-pass-cutover.md` (PG-9, "A gate that scopes gitleaks to the change set owes one branch-history gitleaks detect"). Sibling site repos' `CLAUDE.md` and `.claude/skills` hold no such line (`grep` over `~/Projects/*/.claude/skills ~/Projects/*/CLAUDE.md`: only a copy of dotfiles-pass at `~/Projects/workstation`).

### 10. Nothing parses the `Stops:` line: CONFIRMED (~65 words)

Commands (counts):
- `grep -rn 'Stops' ~/.dotfiles/bin` gives 0. `grep -rn 'Stops' ~/.dotfiles/tests` gives 0. `grep -rn 'Stops' ~/.dotfiles/scripts` gives 0.
- `grep -rn 'Stops' building-from-specs --exclude-dir=results` gives 6 hits (listed in claim 14).
- `claude-show-merge`, `claude-waiting`, `claude-as`, `claude-sessions`, `task-report`: 0 hits for `Stops`, and none matches `^Stops:`.

Every mention (non-results): `REF/writing-a-spec.md` L52, L53, L142; three eval sample specs (claim 14). Not parsed, only read by a person. Prose that would go from writing-a-spec L51-54:

> The spec's tasks heading is followed, ahead of the first task, by one `Stops:` line that lists each Ask merge in merge order with the tasks that wait on it, so Geoff sees at approval where a chain stops for him ("Chains"). For example, Stops: `store`, Geoff's merge, which `web` and `cli` wait on; then `docs`, which nothing waits on.

(60 words), and from L141-142: "An amendment that changes a task's parent or its files screens the tier again for each task not yet launched, and it rewrites the `Stops:` line." (cut "and it rewrites the `Stops:` line", 5 words). Total ~65. Nothing in SKILL "Chains" mentions `Stops:` even though writing-a-spec cites it ("Chains"), so the citation is dangling. The Parent lines already say which tasks wait on which.

### 11. SKILL "Chains" states the model, effort, and mode `claude-as chain` sets: CONFIRMED (~15 words)

SKILL L98-100:

> Geoff starts a chain in the session he talks to, from the repo's main checkout, on Sonnet at medium in auto mode and without the launch line's `--settings` (this session is the one that merges).

`claude-as` L90: `exec env -u ANTHROPIC_API_KEY claude --model sonnet --effort medium --permission-mode auto "$@"`. "on Sonnet at medium in auto mode" (7 words) only restates it. "without the launch line's `--settings`" is not set by the script (it is the absence of flags), so keep it. "from the repo's main checkout" is enforced by `chain_tab` (`-d "$main"`) for `--tab` only.

Same pattern in SKILL "Models" L299-300: "which passes `--model opus --effort high --advisor fable`" (8 words) restates `claude-as` L82. Keep `tests/claude-as.test.sh` L63-65 working: it greps SKILL for the line starting `Start the chain for <spec path> `, so that line in SKILL L106 must stay.

### 12. Prose that `claude-show-merge` already enforces: PARTLY (~70 words)

Script checks: `SIZE_CAP = 400` (L38, `check_size`), `check_files` (Files globs and Ask-only), `check_body` (`## For Geoff` / `## Before merge` and the `From spec` line), `check_spec` (spec as committed before the PR opened).

Statements that only restate a check:

- SKILL L208-209: "A Show task's body holds no `## For Geoff` and no `## Before merge`." (14 words; `check_body`). Also SKILL L141 "That heading stops `claude-show-merge`" (6 words) in the decision table.
- SKILL L251-253: "A Show pull request that changes more than 400 lines, added plus deleted, is an ask. An `Exempt:` line after `Files:` names, in backticked globs, the generated or fixture paths that stay out of the count." (36 words; `check_size`, `line_counts`). The Exempt half is also in writing-a-spec L69-70.
- writing-a-spec L73: "A task's section runs from the heading above its `Name:` line to the next heading of the same or higher level." (21 words; this is the `task_section` docstring).
- writing-a-spec L71-73: "A Show task's `Files:` line has backticked globs that cover every path it will change, and none reaches into its repo's Ask-only list. `claude-show-merge --ask-only <owner/repo>` prints the list, one glob per line, and exits 1 for a repo with none, which has no Show task." (46 words; `check_files`, `--ask-only`). Partly writer-facing (the spec author must pick globs), so cut only the "prints the list ... exits 1" half (~25 words).
- SKILL L258-259 "A pull request that exits 1 is an ask, and one that exits 2 or 3 waits for the next sitting." and chains.md L27-29 "Exit 1 is an ask ... Exit 2 is a failed read ... Exit 3 is a wait" restate the script's docstring (L12-15) and each other. Keep one.
- Spec edits after the PR opened (`check_spec`, L418): no prose in the process files restates this. The nearest text is writing-a-spec L74-75 "Geoff approves each tier with the spec, and a task session never picks its own." which is about approval, not timing. Nothing to cut.

Conservative cut (clearly redundant): 14 + 36 + 21 = ~70 words; up to ~115 with the Files and exit-code sentences. Overlaps with claim 3.

### 13. site-pass vs repo-files on where decisions go: CONFIRMED conflict

SITE L77-78 ("Close checklist"):

> Add the task's design decisions to the site's architecture doc (decisions, not narration) and keep the README and config comments current.

REF repo-files.md L13 (table row):

> | `docs/decisions/` | One decision record per binding decision. The folder appears with its first record. |

and SKILL L141: "it also writes the record to `docs/decisions/` as `Accepted`", plus repo-files.md L174-180 ("A record follows Nygard's format ... A change of mind is a new record that supersedes the old one, which is never edited"). The architecture doc is also named at SITE L15-16 as a path from the site's `CLAUDE.md`. The two disagree: a site task following site-pass appends decisions to a mutable doc, which repo-files forbids for accepted records. Fix is a rewrite, not a cut: site-pass should say a decision record goes to `docs/decisions/` (per `building-from-specs`), and keep "keep the README and config comments current".

### 14. Where `Stops:` is mentioned (for removing it)

Commands and counts:

- `grep -rn 'Stops' ~/.dotfiles/claude/.claude/skills/building-from-specs --exclude-dir=results`: 6 hits.
- `grep -rn 'Stops' ~/.dotfiles/tests`: 0. `grep -rn 'Stops' ~/.dotfiles/bin`: 0. `grep -rn 'Stops' ~/.dotfiles/scripts`: 0.
- `evals/evals.json` and `evals/run_evals.py`: 0 hits.
- `grep -rl 'Stops' building-from-specs/evals/results`: 63 files (67 lines), all historical run output from 2026-12-04 (30), 2026-12-05 (17), 2026-12-06 (16).

The 6 live hits:

1. `claude/.claude/skills/building-from-specs/references/writing-a-spec.md:52` and `:53` (the requirement and the example; claim 10).
2. `claude/.claude/skills/building-from-specs/references/writing-a-spec.md:142` ("and it rewrites the `Stops:` line").
3. `.../evals/files/spec-writing/write-shared-file/samples/pass.md:29` (`Stops: \`search\`, the owner's merge, which \`count\` waits on; then \`count\`, which nothing waits on.`).
4. `.../evals/files/spec-writing/write-shared-file/samples/fail.md:21`.
5. `.../evals/files/spec-writing/write-shared-file/samples/near-miss.md:24`.

The eval `write-shared-file` (evals.json L237-248) grades only whether the two tasks are chained by a `Parent:` line (`"pattern": null`, a question trap), so the Stops line in the three samples is incidental; removing the rule means deleting the line from the three samples (or leaving it as harmless text).

Not part of the requirement (different meaning of "Stops", historical): `docs/plans/*`, `docs/research/*`. Existing spec files that carry a `Stops:` line and would keep it as history: `docs/specs/2026-11-30-backlog-process-design.md`, `2026-12-10-runaway-process-tooling-design.md`, `2026-12-13-chain-tab-handoff-design.md`, `2026-12-14-dakota-laptop-design.md`, `2026-12-17-dakota-pavilion-design.md`, `2026-12-17-proton-pass-cleanup-design.md`. The tick (chains.md "A tick" step 7) already writes the sitting note of "each task waiting on a merge" at run time, so the info exists without the spec line.


## Minute estimates

Each estimate starts from a like task in "Measured minutes" and adds the gate (about 6 minutes a run, two runs)
and one fix round. The spec carries only the total and its clause, twice the total.

| Task | Like task, actual | Added | Estimate |
| --- | --- | --- | --- |
| chain-probes | #319, 11 | three probe sessions at up to 10 minutes each, the write-up | 45 |
| watch-close-scripts | #288, 11 | two scripts, fake-`PATH` tests | 36 |
| launch-script | #319, 11 | four checks, the waiver, `--spec` and `--repo`, eight tests | 45 |
| stops-script | #288, 11 | the inference from `Files:`, seven tests | 35 |
| tier-from-files | #274, 18 | four list audits, fourteen globs, nine fixture tests, five sentence swaps, the allow wording | 75 |
| claude-md-moves | #288, 11 | seven moves, three pointers, two descriptions | 35 |
| ready-score | #274, 18 | the shared-red rule in three places with tests, two rewordings, `reds` | 65 |
| chain-scripts | #306, 24 | six prose files, the leg, `evals.json` | 45 |
| merge-terms | #274, 18 | `--terms` and its four tests, `Next:`, the prompt, `CLAUDE.md` | 70 |
| chain-closeout | #274, 18 | a new script and seven tests, the notice and its test, two legs, the allow text | 80 |
| prose-cuts | #323, 21 | fourteen quoted cuts, `Stops:` removal, one grader check | 60 |
| word-ceilings | #316, 106 at full suite | `--words`, the leg, #166, a four-job suite run of about 16 minutes | 80 |

Total 671 minutes. No task is planned past 90.

## Commands not yet run in a chain session

Each ran once by hand on 2026-12-21, or is a probe. None has run inside a task session with
`denyInsteadOfPrompting`, so a refusal there goes to the sitting note:

- `git worktree add --detach` and `env -C` into it (probe 2).
- `claude --bg` with a goal of 8,000 characters (probe 3).
- `claude-as chain --tab` from a tick, not an approving session (the closeout's `--next`).
- `git -C <repo> commit` and `git -C <repo> push` of records on a default branch (the closeout).
- `gh run list --branch main --workflow <file> --limit 1` for the shared-red CI check. Without `--workflow`,
  `gh run list -R glw907/workstation --branch main --limit 1` ran from this session and returned the newest run.

## Spec revision after the two reads, 2026-12-21

The fresh reader and the build-model read found done items that could pass on a wrong result, and the
coordinator settled eleven calls. What changed:

- Count-only checks now pair with a check that the rule still has a home (`prose-cuts` item 2,
  `chain-scripts` item 3, `claude-md-moves` items 1 to 9).
- Probe 1 records each refusal from the denials log, and the item matches each `ts` there.
- `stops-script` infers the tier from `Files:` itself, so it no longer waits on `tier-from-files`.
  `tier-from-files` now waits on the four Show tasks, so their files join the Ask-only list after they merge.
- `tier-from-files` adds the fourteen Ask-only globs, so `chain-scripts` no longer edits `claude-show-merge`.
- `ready-score` rewords the second-read sentence and carries the CI half of the shared-red rule.
- `merge-terms` adds `claude-show-merge --terms`; `chain-closeout` became a script.
- `word-ceilings` folds #166 and shows a padded file failing the leg; `check.sh --leg` exits 2 on an unknown
  leg name today.
- The `prose-cuts` count reads the branch's merge-base, so earlier tasks' cuts don't count toward its 300.
