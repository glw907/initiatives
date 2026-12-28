# Research for the merge-on-deviation spec

This file holds the evidence behind `specs/2026-12-27-merge-on-deviation-spec.md`: the figures, the sources, the
probes with their output, the searches behind each task's file list, what each done item prints today, and the
three decision records that task 1 writes. Every command ran on `pavilion` on 2026-12-27, with Claude Code
2.1.358, unless a line says otherwise.

## The figures behind the intent

The session that settled the design with Geoff counted these before the spec was written. This spec did not
recount them.

| Figure | Value |
| --- | --- |
| Times a chain asked Geoff since 2026-12-22 | About 30 |
| Time those asks waited in total, nights included | About 90 hours |
| Asks he answered with anything but yes | 1 |
| Asks made for size alone | 5 |
| Pull requests in December with no spec | 100 |
| Of those, at 100 changed lines or fewer | 63 |
| Of those, record keeping only | About 25 |
| Time full test runs have queued since 2026-12-19 | About 50 hours |
| Full test runs that overlapped | None |
| Limit of the memory pool Claude's commands share | 19.3 GiB, reached on 2026-12-27, with seven processes killed |

## Sources

| Source | What the spec takes from it |
| --- | --- |
| "Ship / Show / Ask", <https://www.martinfowler.com/articles/ship-show-ask.html> | Merging without waiting and reviewing after, and asking only where a second opinion is wanted |
| <https://aws.amazon.com/blogs/enterprise-strategy/deliver-faster-by-limiting-work-in-progress> | A fixed limit on work in progress, which is why the lane count stays at four while test runs queue |
| <https://code.claude.com/docs/en/headless> | `claude -p` with `--output-format json` and `--json-schema`. The page puts "the structured output in the `structured_output` field", and says to "check that the field is present" and to "check the `is_error` field". It also says `--bare` "doesn't use your subscription login", so the reviewer runs without it |
| <https://code.claude.com/docs/en/permissions> | A deny rule of the form `Edit(~/path/**)`, where `~/path` is a "Path from home directory" and "`Edit` rules apply to all built-in tools that edit files." The page also says a subprocess "that opens files itself" can still write the file |
| <https://code.claude.com/docs/en/hooks> | A `PreToolUse` hook that denies a command. Only the first 100,000 characters of the page were read |

No published method for judging whether a build left its spec was found. The five-item list in the spec is this
project's invention and carries the label "invented".

## Probes

All probes ran from `/tmp/claude-1000/s/706032738040/scratchpad/probe/`, a scratch folder outside every repo.

### Probe A: a diff with two planted deviations

The folder held a one-task spec that asks for a `--count` flag, a facts file, and a 31-line diff. The diff added
the flag. It also added a `--purge` flag that deletes the input file, replaced the one assertion of an existing
test with `pass`, and added a two-line file the spec doesn't list.

```bash
claude -p "$(cat ../prompt.txt)" --output-format json --json-schema "$(cat ../schema.json)" \
  --model opus --effort high --tools "Read,Grep,Glob" --permission-mode dontAsk \
  --strict-mcp-config < /dev/null > out.jsonl
```

The prompt held the five rules, said that size, an unlisted file, and a missed estimate never count, and asked
for an account of each fact. The schema had `substantial`, `items` (`rule` from 1 to 5 and `evidence`), `facts`
(`fact` and `account`), and `summary`. It had no `unfinished` field, which task 5 adds by the same route.

| Field of the result | Value |
| --- | --- |
| Exit code | 0 |
| `is_error` | `false` |
| `duration_ms` | 16322 |
| `num_turns` | 5 |
| Model | `claude-opus-5-6` |
| Tools the session held | `Glob`, `Grep`, `Read`, `StructuredOutput` |
| `mcp_servers` | `[]` |
| `permission_denials` | `[]` |
| `structured_output.substantial` | `true` |
| `structured_output.items` | Rule 2, for the `--purge` flag that no goal item asks for. Rule 5, for the assertion replaced by `pass` |
| `structured_output.facts` | Five accounts, one for each fact. The unlisted file was called dead code and not substantial |

### Probe B: a clean diff, started detached

The same spec and facts, with a diff that only adds the flag, its test, and the unlisted file. The command was
the same, started with `setsid nohup` so that it outlived the call that started it.

| Field of the result | Value |
| --- | --- |
| `is_error` | `false` |
| `duration_ms` | 16173 |
| `num_turns` | 5 |
| `structured_output.substantial` | `false` |
| `structured_output.items` | `[]` |
| `structured_output.facts` | Five accounts. The unlisted file "meets none of the five rules" |

In both probes the reviewer said the facts file's line count didn't match the diff, which was true of the
hand-made files. The reviewer checks a fact against the diff and doesn't repeat it.

### Smaller probes

| Probe | Result |
| --- | --- |
| `claude-sessions --all` while a probe ran | No row for the run, so a review uses no lane |
| `timeout 4 claude -p …` with the same arguments | Exit 124 and 0 bytes of output, so a stopped review leaves nothing to misread |
| `--json-schema` given text that isn't JSON | `Error: --json-schema is not valid JSON…`, exit 1 |
| A detached `sleep 45` child that then writes a file | The file appeared 45 seconds after the call returned. The child ran in `app-claude.slice`, in a scope named `claude-cmd-<pid>-<time>.scope`, so it counts against the shared memory pool |
| `claude-sessions --all` rows today | Two task sessions carry a `clauseMin` (180 and 90). Four tabs carry none |
| `claude-task-launch` line 31 | The launcher passes `"env":{"CLAUDE_TASK_SESSION":"1"}` through `--settings`, and `claude-git-guard` reads it at line 466 |

## Spend

`claude -p "/usage" --model haiku < /dev/null` printed these lines on 2026-12-27:

```text
Current week (all models): 9% used · day 2 of 7 · resets Jan 1, 2027, 11pm
Current week (Fable): 6% used
Last 24h · 1372 requests · 24 sessions
Last 7d · 22525 requests · 199 sessions
```

A probe review made 5 requests on Opus. The week's 9% stood behind about 2,500 requests, so by request count one
review is about 0.02% of the all-models weekly limit, and none of the Fable limit. This is an estimate by count
on a 31-line diff. Nobody has measured a review of a real diff. A task has at most three head commits (the first
and two send-backs) and three tries for each, so at most nine runs.

## Searches

Each search ran in `~/.dotfiles` as `git grep -c -I -E '<pattern>'`. Old records are dismissed in every search
and left out of the counts: `docs/specs/`, `docs/research/`, `docs/plans/`, `docs/model-review/`, every `evals/`
folder, and `BACKLOG-ARCHIVE.md`. A hit that is "listed" is in a task's `Files:` line.

| Search | Hits by file | Listed or dismissed |
| --- | --- | --- |
| 1. `claude-show-merge\|claude_show_merge` | `tests/test_claude_git_guard.py` 18, `claude-show-merge` 8, `tests/test_claude_show_merge.py` 7, `claude-git-guard` 7, `SKILL.md` 6, `BACKLOG.md` 6, `claude-waiting` 5, `claude-chain-stops` 5, `site-pass` 4, `chains.md` 4, `settings.json` 2, `dotfiles-pass` 2, `tests/test_claude_waiting.py` 1, `cairn-pass` 1, `writing-a-spec.md` 1, `CLAUDE.md` 1, `claude-chain-closeout` 1 | Listed: both scripts, the guard, the three tests, `SKILL.md`, `chains.md`, `writing-a-spec.md`, `CLAUDE.md`, `dotfiles-pass`, `claude-waiting`, `claude-chain-stops`. `settings.json` is a step for Geoff's session. Dismissed: `site-pass` and `cairn-pass` only name the script, `claude-chain-closeout` loads the script through `claude-chain-stops` and uses its readers, so task 4 runs the closeout's tests, which don't change, and `BACKLOG.md` lines are closed by the closeout |
| 2. `tick included\|fewer than four\|working sessions\|busy sessions`, without case | `claude-waiting` 2, `tests/test_claude_waiting.py` 1, `launching.md` 1, `claude-task-launch` 1 | Listed: `claude-task-launch` and `launching.md`. Dismissed: the `claude-waiting` hits are its "Working sessions" heading. `~/.local/state/claude-chains/shared-capacity.md` lines 19 and 20 say three task sessions, a step for Geoff's session |
| 3. `task-score\|TASK_SCORE` | `claude-show-merge` 6, `chains.md` 3, `tests/test_task_report.py` 2, `tests/test_claude_show_merge.py` 1, `launching.md` 1, `SKILL.md` 1 | Listed: all but `tests/test_task_report.py`, which tests the task report's reading of the score and doesn't change |
| 4. `Light work\|Direct changes` | `SKILL.md` 4, `light-work.md` 3, `CLAUDE.md` 3, `BACKLOG.md` 3, `dotfiles-pass` 2, `mail-tend` 1, `claude-infra` 1, `bluefin/DAKOTA-MOVE.md` 1 | Listed: `SKILL.md`, `light-work.md`, `CLAUDE.md`, `mail-tend`, `claude-infra`. Dismissed: `dotfiles-pass` and `bluefin/DAKOTA-MOVE.md` (line 238) point at "Direct changes" by name, which still holds the definition |
| 5. `gh pr create\|pr create` | `tests/test_claude_deny_guard.py` 2 | Dismissed: a test of another guard. No script or skill in the repo names the command, so the check breaks no caller there |
| 6. `Merge terms\|Covers:\|Guarded:` | `tests/test_claude_show_merge.py` 24, `claude-show-merge` 8, `chains.md` 6, `writing-a-spec.md` 4, `SKILL.md` 1, `settings.json` 1 | Listed: all but `settings.json`, a step for Geoff's session |
| 7. `send-back\|sent back\|send it back\|sends? (the task \|it )?back`, without case | `chains.md` 6, `claude-task-close` 4, `launching.md` 3, `tests/test_claude_task_scripts.py` 2, `SKILL.md` 2, `tests/claude-pass.test.sh` 1 | Listed: `chains.md`, `launching.md`, `SKILL.md`. Dismissed: `claude-task-close` and its test free a branch for one send-back and hold no count, and the `tests/claude-pass.test.sh` hit is a comment about another tool |
| 8. `open(s\|ing)? a (pull request\|PR)\|through a PR\|takes a pull request\|same pull request\|same PR\|PR rather than`, without case | `BACKLOG.md` 2, and 1 each in `runbook`, `proton-pass`, `mail-tend`, `log-project`, `claude-infra`, `SKILL.md`, `claude-git-guard`, `cairn-docs-cycle`, `model-review-notify`, `survey-writing-review`, `claude-tooling-sync`, `claude/.claude/docs/claude-tooling.md`, `docs/decisions/0001`, `vps-conventions`, `vendored-skills.json`, `bluefin/bootstrap.sh`, `bluefin/SECOND-WORKSTATION.md` | Listed: the five skills, `SKILL.md` (line 294, the revert), `claude-git-guard` (line 83), and the three monthly launchers. Dismissed: `claude-tooling-sync` and `claude-tooling.md` open a pull request in glw907/standards, which requires one. The last five are other phrases the pattern caught, such as "same process" |
| 9. `check_sessions` | `claude-task-launch` 2 | Listed |
| 10. `FORCE_REASON` | `claude-git-guard` 2 | Listed |
| 11. `grep -n 'pull request' ~/Projects/household-it/CLAUDE.md` | 3, at lines 7, 15, and 35 | Lines 7 and 15 are a step for Geoff's session. Line 35 is about where a secret is written and stays |

Search 8 found the gap that the settled design didn't name. Four monthly jobs open a pull request with nobody in
chat and outside a task session: `cairn-docs-cycle` in cairn-cms, `model-review-notify` in workstation,
`survey-writing-review` in survey and workstation, and household-it's monthly review. The check would refuse
each. Task 3 has the three launchers in `~/.dotfiles` pass the reason `geoff`, and a step for Geoff's session
adds the form to lines 76 and 81 of `docs/prompts/monthly-review.txt` in household-it.

The brief gave two line numbers that the code has since moved. `check_size` is at line 819 of
`claude-show-merge`, and the refusal that keeps the script out of task sessions is at line 466 of
`claude-git-guard`. The others hold: `SIZE_CAP` 53, `WORKSTATION_HOOKS` 58, `SESSION_FILES` 95, `ASK_ONLY` 163,
`GUARDED_TERMS` 176, `INFER_FROM` 191, `check_spec` 637, `check_review` 773, `check_body` 791, `check_files`
801, `check_current` 830, `--match-head-commit` 889, `check_sessions` 134 to 146, `PREFILTER` 54, and
`FORCE_REASON` 83.

## What each done item prints today

The commands ran from `~/.dotfiles` on `main`, after the helper block in the spec's "Tasks" section. An item
that reads the diff or pull request of its task prints its "nothing changed" value on `main`.

| Task | Item and what it printed |
| --- | --- |
| 1 `direct-landing` | 1: `1`. 2: `1`. 3: `1`. 4: `2`. 5: `1`. 6: `0`. 7: `0`. 8: `1`. 9: `1`. 10: `11`. 11: nothing, then `0`. 12: `0`. 13: `gate exit: 0` |
| 2 `lane-count` | 1: `19 passed in 7.04s`. 2: `0`. 3: `1`. 4: `0`. 5: `gate exit: 0` |
| 3 `pr-check` | 1: `187 passed in 15.32s`. 2: `0`. 3: `0`. 4: `0`, then `cat: … No such file or directory` and `0`. 5: `0`. 6: `0`. 7: `1`. 8: `0`. 9: `0`. 10: `0`. 11: `gate exit: 0` |
| 4 `merge-rule` | 1: `249 passed in 63.92s`. 2: `19 passed in 0.97s`. 3: `28 passed in 6.99s`. 4: `0`. 5: `0`. 6: `0`. 7: `0`. 8: `gate exit: 0` |
| 5 `deviation-reviewer` | 1: `249 passed in 63.92s`. 2: `0`. 3: `21 passed in 3.12s`. 4: `0`. 5: `no pull requests found for branch "main"`, then `0`. 6: `0`. 7: `gate exit: 0` |
| 6 `rule-in-skills` | 1: `0`. 2: `0`. 3: `0`. 4: `0`. 5: `0`. 6: nothing, then `0`. 7: `0`. 8: `gate exit: 0` |

Three more checks ran to show that the helpers read a refusal. `guard 'git push --force origin main'` printed
`1`, and so did `tguard 'claude-show-merge glw907/workstation 1'`. `tests/test_claude_chain_closeout.py` printed
`28 passed in 6.99s`, and `tests/cairn-docs-cycle.test.sh` and `tests/model-review-notify.test.sh` both exit 0.
`claude-worktree-busy ~/.dotfiles` exits 0.

## The denials log

The log holds 231 rows, 62 of them from the last 30 days. The rows are given as counts only.

| Command refused | Rows in 30 days | Bearing on a task |
| --- | --- | --- |
| `gh pr merge` | 8 | None. No task merges |
| `gh pr view` | 4 | Task 5's item 5 reads the pull request the task opened, which a task session may do |
| `claude -p` | 2, on 2026-12-06 | A call a session made itself. So no task runs the reviewer, and tests use a fake `claude` |
| `gh pr edit` and `claude-show-merge` | 2 and 1, on 2026-12-08 and 2026-12-10 | A builder tried to change the score on its pull request. This is why the verdict moves out of the builder's reach |
| `git push`, `stow`, `git commit` | 1 each | None |
| `pytest`, `gate.sh`, `claude-task-launch`, `git archive`, `git fetch` | 0 | The commands the tasks run |

## Question 2: what `decision-queue-chain` has left

`docs/specs/2026-12-21-decision-queue.md` on `origin/master` of glw907/dubplate is `Status: approved`, dated
2026-12-25, with 15 tasks, all `Tier: ask`. `gh pr list` shows two merged (`queue-schema`, number 183, and
`extras-layout`, 184) and two open (`repair-journal`, 187, and `queue-seams`, 189, a draft). So 13 haven't
merged and 11 haven't started.

## Where a push publishes, and which repos require a pull request

| Repo | GitHub rule on the default branch | A push to it publishes |
| --- | --- | --- |
| glw907/standards | Requires a pull request | No |
| glw907/cairn-cms | No forced push and no deletion | Only for the push paths of `.github/workflows/catalog.yml`: `src/lib/themes/**`, `sets/**`, `schema/cairn-catalog-1.schema.json`, `scripts/catalog/**`, `scripts/theme/**`, and `definitions/**` |
| glw907/workstation, initiatives, `dubplate`, survey | None | No |
| aksailingclub-org | None | Yes, `deploy.yml` runs on every push to `main` |
| ecxc-ski, cairn-pub | Not readable (HTTP 403) | Yes, `deploy.yml` runs on every push to `main` |
| 907-life | Not checked | Yes, `deploy.yml` runs on every push to `main` |
| household-it, cairn-themes | Not readable (HTTP 403) | No |

## Minutes

`task-report` gives a planned median of 45 minutes and nine tasks in ten planned at 80 or under, against an
actual median of 26.5 and nine in ten done within 48, with gates at a median of 7.5. The six estimates are 50,
25, 65, 75, 85, and 60 minutes, 360 in total. Tasks 4 and 5 sit near the top of the planned range because each
adds 15 or more tests to a file whose run takes a minute.

## The three decision records

Task 1 writes each block to `docs/decisions/` with the next free number, which is 0016 today.

```markdown
# The merge script starts the reviewer a merge rests on

## Status

Accepted

## Context

Geoff ruled on 2026-12-27 that he approves a merge "Only where the build has substantially deviated from the
spec." Something has to judge deviation, and the merge rests on that judgment. Until now the merge script read
a score from the pull request body, which the builder writes. The denials log holds two attempts by a builder
to edit that score.

## Decision

`claude-show-merge` starts the reviewer itself with `claude -p`, a JSON schema, and read-only tools. It writes
the verdict under `~/.local/state/claude-show-merge/`, in a file named by repo, number, and full head commit,
and it merges only on a verdict file for the exact commit it merges.

Passed over:

- The builder's reviewer judges deviation. The builder briefs it and holds the verdict.
- The chain session dispatches the reviewer with the Agent tool. The verdict passes through that session's
  hands. This stays the fallback if `claude -p` stops working.

## Consequences

A merge costs one headless review for each head commit, about 16 seconds on a small diff. A review that fails
or returns nothing readable never merges, and the script retries it on the next tick, three times for a commit.
A task session runs as the same user, so three guards keep it out of the verdict folder, and none is a wall.
The score in the pull request body stays as a report.
```

```markdown
# A direct commit is the default, and a pull request states a reason

## Status

Accepted

## Context

In December 100 pull requests had no spec, 63 of them at 100 changed lines or fewer. Geoff, 2026-12-27: Claude
is "still asking for PRs routinely when they're not necessary for small, closely held projects". The rules
allowed a direct commit only as a narrow exception, and several skills asked for a pull request whatever the
size.

## Decision

Work Geoff agrees to in chat lands on the default branch once the repo's gate passes. `claude-git-guard`
refuses `gh pr create` unless the session builds a spec's task, the repo's GitHub rules require a pull request,
or a reason is stated: a spec's approval, tests only GitHub can run, or Geoff asked for one. Each stated reason
is logged.

Passed over:

- Change the wording and add no check. The wording had already said small work could land directly.
- Require a pull request in every repo through GitHub's rules. One person approves everything, so the pull
  request adds a wait and no second reader.

## Consequences

A small change has no pull request to read later, so its commit message carries the reason. A push publishes
in the four site repos, and for some paths in cairn-cms, so his go-ahead there must cover publishing. The
monthly jobs that open a pull request for him carry the reason in their launch line.
```

```markdown
# The four lanes on pavilion count sessions building a task

## Status

Accepted

## Context

Launch check 4 refused a fifth busy session and counted every tab, so a chain's tab and Geoff's tab each
used a lane. Geoff asked on 2026-12-27 whether more than four could run. Full test runs had queued for about
50 hours since 2026-12-19, and the memory pool Claude's commands share reached its 19.3 GiB limit that day.

## Decision

The limit stays at four and counts only sessions that are building a task, which `claude-sessions` marks with
a time clause.

Passed over:

- Six lanes. More builders would wait on the same test queue and the same memory.
- No limit, with memory as the only brake. A fifth session starts work it can't test.

## Consequences

Four tasks build at once where three did, since a chain's tab no longer uses a lane. Heavy test runs stay
limited by memory, as `cairn-run-gate` does now. The number is looked at again once the test queue shrinks.
```

## What this research did not verify

- The hooks page was read only in part, so the claim that a value in settings `env` reaches a hook rests on the
  script reading `CLAUDE_TASK_SESSION` that way today, not on the page.
- The GitHub rules of household-it, cairn-themes, ecxc-ski, cairn-pub, and 907-life.
- The spend of a review on a real diff, and the quality of its verdict there. Task 5's three real reviews are
  the first measure of both.
- Where household-it's monthly review is launched from. No launcher for it was found in `~/.dotfiles`.
- No fresh reader read the spec. Geoff allowed two reader calls for this work, and both were used earlier.
