# A Show pull request over 400 changed lines waits for Geoff

Status: built. Its task merged as workstation 322 on 2026-12-06, with `SKILL.md` at 3,340 words, which Geoff accepted. Geoff approved it on 2026-12-05 ("Approved & merge."), with the default to each point in "Before approval".

## Intent

Geoff, 2026-12-05: "start the #130 spec while that runs." For a large change he chose "Cap, spec can exempt".

- Goals: a Show pull request is an ask when it changes more than 400 lines, added plus deleted, outside the
  paths its spec exempts.
- Non-goals: a cap for each repo, and edits to the three files that `guide-edits` of
  `2026-12-05-process-round-spec.md` is changing.
- Failure: a pull request over the cap merges with no word from Geoff, or one under it stops.

## Approaches considered

The plainest count is the pull request's totals, which can't leave a path out. The pick sums the `additions`
and `deletions` that the script's files read at line 341 already returns. Adopting Claude Approvals would
replace a working part.

The cap is 400. Six of the eight Show merges changed 193 lines or fewer, and the other two 1,453 and 12,580
(`../research/2026-12-05-show-sizes.md`). No exemption would have covered those two, so both would have been
asks.

## Mechanisms

- The limit is documented as `pr/diff_lines`, "Changed lines in the whole pull request"
  (<https://code.claude.com/docs/en/approvals-policy>). Its number, 400, is measured from the eight merges.
- The count is documented (<https://docs.github.com/en/rest/pulls/pulls#list-pull-requests-files>) and probed:
  the per-file sums equal the totals (research file). One task, so no assumption is shared.
- The `Exempt:` line is invented, from Geoff's ruling.

## When it goes wrong

Over 400 counted lines, the script exits 1 and the pull request is an ask. A bad count is a failed read, exit
2, and a wrong `Exempt:` line fails `spec`, as item 3 lists. A binary file counts as 0 lines.

## Files and searches

`git grep -n -i -E 'eleven checks|all eleven|11 checks'` outside `docs/`, the backlog files, and stored
results: 1 hit, the script's line 6, which changes. `git grep -n -E 'startswith\("(Tier|Files):'`, also
outside `tests/`: 3 hits. Two are the script's lines 282 and 283, and `claude-waiting` line 164 reads only
the tier. No choice passes the screen of `planning-a-system.md`.

## Commands and refusals

Of the denials log's 171 rows since 2026-11-05, none names `claude-show-merge`, `pytest`, or `gate.sh`. The
worktree guard refused the last round's `origin/main` export (#89), so each done item is one command or
pipeline. Each ran today, and `claude-git-guard` under `CLAUDE_TASK_SESSION=1` denied none.

## Before approval

Two points are Geoff's, both built in by default.

1. The record row and the `--report` line carry the counted and exempt lines of each merge, so he sees what
   an exemption let through. Without it, step 3 and item 3's last test go, and items 2 and 3 want one test
   fewer.
2. The cap holds in every repo once the main checkout pulls the merge. cairn-cms's `editor` round is running,
   with Show merges of 163 and 193 lines. Otherwise the merge waits for that round.

Read today: no process-round task names this task's files. Four sessions are working, so `launching.md`
check 4 holds the launch. The week reads 25 percent for all models and 37 for Fable.

## Tasks

Stops: `show-size-limit`, Geoff's merge, which nothing waits on.

The task builds on Sonnet at medium, and `standards:diff-reviewer` reads it with
`standards:python-conventions`. It takes no outside input and touches no sign-in or data path. Skill text
follows `~/.claude/docs/voice/agent-facing.md`. Each done item is one Bash call from the worktree's root on
the final commit.

### Task 1: the size check

Name: show-size-limit
Tier: ask
Files: `bin/.local/bin/claude-show-merge`, `tests/test_claude_show_merge.py`, `claude/.claude/skills/building-from-specs/SKILL.md`
Parent: none

1. `task_section`'s result gains `exempt`, the section's `Exempt:` line, and `exempt_globs`, its globs in
   backticks, read as `Files:` is. No line is fine. `check_spec` holds `exempt` to the committed copy as it
   holds `Tier` and `Files`.
2. A twelfth check, `size`, goes after `files` and before `current`, in the script and in the tests' `CHECKS`
   (line 27), against `SIZE_CAP = 400`. It sums `additions` plus `deletions` over `self.files()`, each a
   non-negative int that isn't a `bool`, as line 472 tests. An entry is exempt when each path it names,
   `filename` and `previous_filename`, matches an `Exempt:` glob. A failure reads as items 4 and 5 show, and
   adds `, with <m> more exempt` when `m` is 1 or more.
3. The record row gains `lines` and `exemptLines`, each null when the files read failed or reached
   `FILES_CAP`, and `--report` adds them to a merged row in the forms item 3 gives.
4. In the tests, the files entries at lines 164, 517, and 524 gain `additions` and `deletions`.
5. In `SKILL.md` "Merging", the two sentences that done item 7 quotes go inline after "is still Ask." (line
   221) and before "The tick runs the script", wrapped into the same paragraph.

| Item | Claim | Command | Today | After |
| --- | --- | --- | --- | --- |
| 1 | The script holds the cap, and its docstring says twelve checks | `grep -c -e '^SIZE_CAP = 400$' -e 'all twelve checks' bin/.local/bin/claude-show-merge` | `0` | `2` |
| 2 | The tests pass | `uv run --with pytest --no-project python -m pytest tests/test_claude_show_merge.py -q -p no:cacheprovider` | `74 passed` | `83 passed` or more |
| 3 | Nine tests hold the rules, each with `size` in its name. 400 counted lines pass. 401 exit 1 with the `fail size` line and an ask row. Lines under an `Exempt:` glob stay out of the count. A file moved out of an exempt path counts. A count that is missing, negative, or a `bool` exits 2. A files list of 3,000 entries fails `size`. A second `Exempt:` line, or one with no glob in backticks, fails `spec`, and one inside a code fence exempts nothing and names no problem. One added after the pull request opened fails `spec`. The row holds both sums, or nulls at 3,000 entries. The report ends a merged row whose `lines` is a number with ` It changed <n> lines.`, adds `, with <m> more exempt` before the period when `m` is 1 or more, and prints any other row as today. | `uv run --with pytest --no-project python -m pytest tests/test_claude_show_merge.py -q -p no:cacheprovider -k size` | `74 deselected` | `9 passed` or more |
| 4 | `dubplate` 37 would have been an ask | `bin/.local/bin/claude-show-merge glw907/dubplate 37 --spec ~/Projects/dubplate/docs/specs/2026-11-23-architecture-cleanup.md --task harness-corpus --dry-run \| grep ' size'` | no line | `fail size: 12580 changed lines, over the cap of 400` |
| 5 | cairn-cms 278 would have been an ask | `bin/.local/bin/claude-show-merge glw907/cairn-cms 278 --spec ~/Projects/cairn-cms/docs/internal/plans/2026-11-30-cleanup-delete-spec.md --task delete-engine --dry-run \| grep ' size'` | no line | `fail size: 1453 changed lines, over the cap of 400` |
| 6 | Workstation 319, at 98 lines, passes | `bin/.local/bin/claude-show-merge glw907/workstation 319 --spec ~/Projects/initiatives/claude-config-alignment/specs/2026-12-05-process-bugs-spec.md --task busy-worktree --dry-run \| grep ' size'` | no line | `pass size` |
| 7 | "Merging" holds the rule | ``tr -s ' \n' ' ' < claude/.claude/skills/building-from-specs/SKILL.md \| grep -c -F 'is still Ask. A Show pull request that changes more than 400 lines, added plus deleted, is an ask. An `Exempt:` line after `Files:` names, in backticked globs, the generated or fixture paths that stay out of the count. The tick runs the script'`` | `0` | `1` |
| 8 | The skill file grows by the rule alone | `wc -w < claude/.claude/skills/building-from-specs/SKILL.md` | `3276` | 3,320 or fewer |
| 9 | Only the task's files changed | `git diff --name-only origin/main...HEAD` | no line | the three paths of `Files:` |
| 10 | The gate passes | `bash scripts/gate.sh` | `gate exit: 0` | `gate exit: 0` |

Minutes: 41 (#308, this script and its test, 10 measured; the exemption and the record, 9, unmeasured; the
skill text, 3; review 13; gate 6). Clause: 82.

## Backlog sweep

#130 folds, and Geoff's session closes it after the merge. Its milestone stays open: #115 keeps, and #157 and
#159 fold into the process round. No On touch placement names a task file, and `check-backlog --due` prints
nothing.

New, on the trigger of `guide-edits` merging: add the `Exempt:` line to the section lines of
`references/writing-a-spec.md`, lines 55 to 60.

## Calls made

- A moved file is exempt only when both its paths are.
- A fenced `Exempt:` line names no problem.
- At 3,000 entries, `size` fails beside `files`.
