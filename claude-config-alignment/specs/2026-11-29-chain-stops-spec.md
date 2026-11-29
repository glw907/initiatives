# A chain launches every ready task and names its stops

Status: approved. Geoff approved it on 2026-11-29 ("Spec approved").

The evidence is in `../research/2026-11-29-chain-stops.md`.

## Intent

Geoff, 2026-11-29: "The cleanup chain keeps stopping for each merge, resulting in very slow clock progress." And:
"It *seems* like we're just stopping for ceremony rather than for a real issue." The 11-28 process spec set the
goal that "a chain runs overnight without him".

On 11-29 the dubplate cleanup chain's tick never launched `web`, whose `Parent:` text names `server-data`, merged
as #33 at 08:13Z. STATUS listed the remaining tasks as one line "in merge order", and the tick read that as a
serial line. PR #34 went ready at 11:30Z and merged at 20:02Z, so `web` could have been building for most of a day.
Separately, the 11-28 serial amendment changed every parent and screened no tier, so Geoff approved it without
seeing that the chain would stop at all ten merges. Re-screening later moved one task to Show. The other nine
touch Ask-only paths.

- Goals: a tick launches every task whose parent has merged, and a chain spec shows Geoff at approval where it
  stops.
- Non-goals: the Ask-only lists, approving an Ask merge in advance, how a pull request files questions, and
  dubplate's STATUS.
- Failure: `SKILL.md` ends longer than it starts, a new script holds a process rule, or a tick reads task order
  from anything but the spec's `Parent:` lines.

## Geoff's rulings

On 2026-11-29 he chose this scope, "Launch order + stops", over a third edit to non-blocking questions and over
reopening the Ask-only lists.

## Approaches considered

1. **Two text edits in `building-from-specs` (the pick).** Geoff's 11-28 words keep process rules in text a model
   reads.
2. **A lint script that reads a chain spec and prints its stops.** It is stronger than text, but the 11-28 spec
   counts "a new script holds a process rule" as failure.

## Mechanisms

Tiers follow Ship/Show/Ask (Wilsenach, <https://www.martinfowler.com/articles/ship-show-ask.html>). The `Parent:`
and `Stops:` lines are workstation conventions with no outside source. `claude-show-merge`'s `task_section` reads
only `Tier:` and `Files:`, so a `Parent:` line changes none of its checks (probe: `task_section` run on the cleanup
spec, 2026-11-29). `check_spec` ignores a tier changed after a pull request opened, so a re-screen counts only for
a task not yet launched.

## When it goes wrong

A spec approved before this change writes its parents inline. The tick reads that inline `Parent:` text, and no
old spec is rewritten. A `Stops:` line that disagrees with the tiers is a fresh-reader finding.

## Files and searches

Run in `claude/.claude/skills/building-from-specs/`. Hits under `evals/` are recorded transcripts, dismissed.

- `grep -rn -i -E 'parent|builds on' --include=*.md`: 17 hits outside `evals/`. These change: `SKILL.md:99-101`,
  `chains.md:28`, and `writing-a-spec.md:47`. The rest (`SKILL.md:3,36,108`, `chains.md:3,37,42,44,45`,
  `writing-a-spec.md:66,74,77`, `planning-a-system.md:5`) agree with the new rule or use the words in another sense.
- `grep -rn -i 'merge order'`: 1 hit, `writing-a-spec.md:48`, which changes.
- `grep -rn -i 'launch prompt'`: 1 hit, `SKILL.md:106`, which changes.

## Commands and refusals

The task runs the Edit tool, `grep`, `wc`, `git`, `bash scripts/gate.sh`, and `gh pr create`. The denials log
holds 31 rows under `~/.dotfiles` since 10-30, and none is one of these commands.

## Live sessions

`dotfiles-3d` is in `~/.dotfiles`, and `claude-worktree-busy ~/.dotfiles` exits 1 today, so the task launches
only after that check passes. `web` and `harness-shape` work in dubplate and touch no file here.

## Tasks

Stops: `chain-stops`, Geoff's merge. Nothing waits on it.

### Task 1: the chain text

Name: chain-stops
Tier: ask
Files: `claude/.claude/skills/building-from-specs/**`
Parent: none

The task is Ask, since `building-from-specs` is on workstation's Ask-only list. It makes these edits:

1. `references/writing-a-spec.md`: the line block gains `Parent: <task name>` or `Parent: none`. Line 48's
   "The spec gives the merge order" becomes a `Stops:` line under the spec's task heading, ahead of the first
   task: each Ask merge in merge order, with the tasks that wait on it. "Before approval" gains one rule: an
   amendment that changes a parent or a task's files screens again the tier of each task not yet launched and
   rewrites `Stops:`.
2. `references/chains.md` "A tick" step 5: a task's parent is its `Parent:` line in the spec on the default
   branch, or the inline `Parent:` text of a spec approved before that line existed, never from STATUS.
3. `SKILL.md:99-101` and `:106`: the first sentence names the `Parent:` line in place of "the task it builds
   on", and the launch-prompt sentence says the prompt lists no task order. `SKILL.md` gains no words.

Done when, run from `claude/.claude/skills/building-from-specs/`:

| Item | Command | Today | After |
| --- | --- | --- | --- |
| 1 | `grep -c '^  Parent: ' references/writing-a-spec.md` | `0` | `1` |
| 2 | `grep -c 'Stops:' references/writing-a-spec.md` | `0` | 1 or more |
| 3 | `grep -c 'not yet launched' references/writing-a-spec.md` | `0` | 1 or more |
| 4 | `grep -c 'gives the merge order' references/writing-a-spec.md` | `1` | `0` |
| 5 | `grep -c 'never from STATUS' references/chains.md` | `0` | `1` |
| 6 | `wc -w < SKILL.md` | `2956` | 2956 or fewer |
| 7 | `bash scripts/gate.sh` from the worktree root | not run: `dotfiles-3d` holds the checkout | `gate exit: 0` |

Reviewer: `standards:diff-reviewer`. Minutes: 35, from the like task #286 `process-text` (the same files, 23
measured) plus review 13. `task-report --repo workstation` gives a median of 19 over 18 tasks. Time clause: 70.
Model: Opus at medium.

## Backlog sweep

`~/.dotfiles/BACKLOG.md` #128 (a finished session read as `blocked`) and #95 (a session that stops on an API
error) touch ticks and stay open, since neither concerns launch order. #123's eval case concerns which session the
launch prompt names, and stays open.

## Calls made

- The `Stops:` line sits under the spec's task heading, ahead of the first task, so no task section carries it.
- Inline parents in old specs stay valid rather than being rewritten.
- `SKILL.md`'s wording changes in place, so its word count holds.
