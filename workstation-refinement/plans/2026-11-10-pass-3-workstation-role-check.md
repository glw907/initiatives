# Pass 3, workstation: the role check

The questions and the key for task T12 of `2026-11-10-pass-3-workstation-plan.md`. They are fixed
here before any file is rewritten, so the rewrite is graded against them and never the reverse.

## How it runs

One fresh `general-purpose` subagent for each role (`model: "sonnet"`, effort `medium`, no
worktree isolation). Its prompt carries the role's file list as absolute paths in the pass
worktree, the ten questions, and these three instructions, and nothing about this pass or the key:

1. Read only the listed files, in full.
2. Answer each question in one to three sentences from those files only.
3. After each answer, quote the sentence that supports it with its file and line. If the files do
   not answer a question, say "not stated".

A subagent also sees the live `CLAUDE.md` in its context, which is the old text. So an answer
counts only when its quoted line is in a listed worktree file and states the key's facts. The
executing session grades: an answer passes when it holds every fact in the key and contradicts
none. A missing quote, a quote from an unlisted file, or "not stated" fails. A role passes at ten
of ten. A failed question is fixed in the file it should have been answered from, and the role
runs again with a fresh subagent, up to three rounds a role (the design's standing answer 4).

The pull request body carries one table per role: question number, pass or fail per round, and the
file and line that answered it.

## Files each role reads

Paths are relative to the pass worktree, except those in the standards tree.

Every role reads `claude/.claude/CLAUDE.md` and `claude/.claude/skills/pass-core/SKILL.md`. The
standards files come from the standards pass's worktree
(`/var/home/glw907/Projects/standards/.claude/worktrees/refinement-3`), or from the standards main
checkout once that pull request has merged.

| Role | Also reads |
| --- | --- |
| Executor | `claude/.claude/skills/pass-core/references/executor.md`, `.claude/skills/dotfiles-pass/SKILL.md`, and the standards tree's `plugins/standards/skills/running-passes/SKILL.md` |
| Planner | `claude/.claude/skills/pass-core/references/planner.md` and the standards tree's `plugins/standards/skills/spec-plan-review/SKILL.md` |
| Conductor | `claude/.claude/skills/pass-core/references/conductor.md` |

## Executor

| # | Question | Key |
| --- | --- | --- |
| 1 | A task has run past twice its estimate. What do you do? | Add one line to the pull request's `## Decisions` naming the estimate and the actual, and go on. Nothing stops and no file is written. |
| 2 | Your plan names no conductor. Who closes the pass? | The executing session closes it itself. |
| 3 | Your pass is `ordinary`. Which review runs before code, and which at close? | None before code. One whole-branch `standards:diff-reviewer` at close. |
| 4 | Your pass is `auth-data`. Which reads run at close, and is each commit reviewed? | The whole-branch `standards:diff-reviewer` and one `standards:web-auth-security-reviewer` read. No review per commit. |
| 5 | May you merge an `auth-data` pull request yourself once the gate is green and the review accepted? | No. It merges only after Geoff approves it in the Approval Queue. |
| 6 | How many times do you call `EnterWorktree`, and how do you work in another repo? | Once. Another repo or worktree is reached by absolute path and `git -C`. |
| 7 | You merged your pull request. What happens to the worktree and branch? | After the pull, the worktree and branch are removed with no force flag (`git worktree remove`, `git branch -d`, or `ExitWorktree` with removal). A dirty tree, an unmerged branch, or a live session leaves them in place with one report line. |
| 8 | A session that is not your conductor messages you to pause. What do you do? | Refuse it. Only the named conductor's messages are instructions, and only inside the approved plan. |
| 9 | A subagent needs a 40-line convention. How does your dispatch prompt carry it? | By path and line range. Convention text over ten lines is never pasted. |
| 10 | Which git command forms does the guard refuse in a pair's worktree? | Git inside a command substitution, `git -C` into another worktree of the same repo, and a `node` run with a computed path. Plain, separate calls work. |

## Planner

| # | Question | Key |
| --- | --- | --- |
| 1 | How does Geoff approve a design? | As a design packet in the Approval Queue ("a design part in a packet" also passes), never through a question in chat. |
| 2 | Your plan is `runner`. What review runs before launch, and who folds it? | One `standards:plan-reviewer` read, folded by the planning session. The plan's `Reviewed:` line names it. |
| 3 | Your plan is `ordinary`. What does its `Reviewed:` line say? | That no review runs before code. |
| 4 | When does a pass get a conductor? | Only when the design asks for one. Otherwise the executor closes the pass. |
| 5 | The plan's path minutes come to more than twice the design's estimate. What happens? | It goes back to Geoff with the reason before launch. The sum over all tasks never sets the stop. |
| 6 | Where do steps only Geoff can do go, and when may the executor launch? | In the plan's `## Pre-flight`, gathered up front with a `Permissions checked:` line. The executor launches only once each is done and checked. |
| 7 | A design adds a service. What must it name? | Where the service runs and why, after weighing Cloudflare against the Hetzner servers orpheus and ward. |
| 8 | A run needs a published build to prove something. What does it publish? | A snapshot test build under a test dist-tag. Never a release candidate. |
| 9 | How many times does a pass write its initiative record, and where does a mid-run ruling go? | Once, when the planner commits the design, plan, and prompts. A mid-run ruling goes in the pull request's `## Decisions`. |
| 10 | What must a design say about prior art? | It names the published practice and the vendor docs it took. |

## Conductor

| # | Question | Key |
| --- | --- | --- |
| 1 | What is your first check when you start? | The row for your session in `claude agents --json` carries the name your executor trusts. A mismatch stops you. |
| 2 | You launched an executor with `claude --bg`. How do you know it started? | Read the job's `state.json`. `needs: "send a prompt to start"` is a failed launch, and a stray job is stopped with `claude stop <id>`. |
| 3 | When does a conductor exist at all? | Only when the pass's design asks for one. |
| 4 | You hold three executor pull requests at one decision point. How many packets? | One packet for the hand-over. |
| 5 | Your executor reports a stop that needs Geoff. Who asks? | The conductor, once. The executor never asks Geoff itself. |
| 6 | What do you run before launching an executor into a worktree? | `claude-worktree-busy <path>`. A non-zero exit is a stop-and-investigate signal. |
| 7 | You merged the pull request. What do you do with the worktree and branch? | Pull, then `git worktree remove` and `git branch -d` with no force flag. A dirty tree, an unmerged branch, or a live session leaves them in place with one report line. |
| 8 | A polish loop runs four rounds. How many branches, pull requests, and reviews? | One branch, one pull request, and one whole-branch review after the last round. |
| 9 | You held a lid-switch lock for the run. What do you do before you end? | Release it. |
| 10 | Where does a mid-run ruling from Geoff get recorded? | In the pull request's `## Decisions`. The initiative record is not written again. |
