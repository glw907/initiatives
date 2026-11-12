# Workstation refinement

## Summary

This initiative cuts what Claude Code work on this workstation costs in tokens and in waiting. It
also removes process and configuration that the 2026-11-10 audit shows not paying for itself, and
it brings the setup in line with Anthropic's published guidance. Success is the baseline table in
`research/2026-11-10-audit.md`, measured again 30 days after the work lands, with each target met.

## Motivation

Geoff asked on 2026-11-10 for a plan that makes development faster and more token-efficient, and
that clears over-engineering. Ten read-only audits and two working sessions supplied the evidence.

Cost concentrates in long sessions and in subagents. The top 10% of sessions hold 91% of main-loop
cache reads, and 47 sessions passed 400K tokens of context. Subagents take 46% of all turns, and 69%
of those turns run on Opus.

The process outweighs the work it guards. A cairn `runner` pass loads about 22,500 words of standing
instruction before any plan or code. In the workstation repo, 675 of 970 commits in 60 days touched
only process paths. `pass-core` was cut to 2,070 words on 2026-10-11 and stands at 5,760.

Several rules fail where they sit. A guard denied 597 gate calls in 30 days for a habit that a prompt
rule already forbids. No tool ties a merge to an Approval Queue decision, although several auto-mode
entries describe that tie. The queue blocks on hand-overs that Geoff approves unchanged: he overrode
none of 670 routine rows.

## Goals

- No main-loop session passes 400K tokens of context, and a session that waits overnight on a
  decision spends no turns waiting.
- A pass loads at most 9,000 words of standing instruction, against 22,500 today.
- `claude-tail-guard` denies fewer than 20 calls a month, against 597, because the gate no longer
  invites the pipe.
- A tool binds every merge that needs Geoff's approval to a logged decision.
- The Approval Queue blocks only for the hand-overs Geoff changes at a measured rate: designs, asks,
  and `auth-data` changes.
- The queue's interface shows what Geoff acts on and drops the controls he never uses, and he can
  attach a note to any passage of an item, including a PR's body and diff.
- Every allow rule, auto-mode entry, skill, hook, and script traces to a current use.
- The user `CLAUDE.md` holds at most 120 lines, and first-turn context in the main repos drops by
  at least 5,000 tokens.
- Thirty days after the work lands, `pass-core` and the user `CLAUDE.md` are no longer than on the
  day it landed.

## Non-goals

- Removing the Approval Queue, or Geoff's approval of a design, an ask, or an `auth-data` change.
- Weakening the secret guards, the whole-branch close review, or the security read on an
  `auth-data` path.
- CI duration, gate-lane capacity, and the score report. Those belong to `dev-speed`, and the audit's
  findings on them go there as research.
- Deciding model and effort pins. `monthly-model-review` decides them, and this initiative supplies
  the usage data and a proposal.
- The repo-side gate work that dubplate's `gate-1` pass already owns.
- A new rule, hook, tool, vendor, or MCP server, unless it replaces a prose rule that the audit
  shows failing.

## Where the work lives

- `workstation`: `settings.json`, the hooks, `cairn-run-gate`, the user `CLAUDE.md`, `pass-core`, the
  adapters, and the `approval-packet` skill.
- `approval-queue`: the command, the board, and the reminder hook.
- `standards`: the shared skills and the reviewer agents.
- `cairn-cms` and `poplar`: small repo-side changes that ride each repo's next product pass.
- Site repos take one-line riders in their next pass. This initiative runs no separate pass in a
  product repo.

## Records

- Research: `research/2026-11-10-audit.md` holds the baseline, the findings by area, and what the
  audits could not verify. `research/tools/` holds the scripts that produced the usage and queue
  figures, so the same measurement reruns.
- Plan: `plans/2026-11-10-workstation-refinement-plan.md` orders the work into three passes and a set
  of stack pilots, and lists the decisions that are Geoff's.
- Design: `specs/2026-11-10-approval-queue-redesign-design.md` covers when a packet is sent, the
  packet page, notes on any text, and how a packet's text is written. The prototype beside it is the
  reference for layout and behavior.
- Research for that design: `research/2026-11-10-packet-writing-test.md` records three runs of a
  fresh agent writing a packet from the new brief, and `research/2026-11-10-writing-corpus.md` lists
  published rule sets and examples with their reuse terms.
- Seams: `dev-speed` takes the gate-lane and CI findings. `monthly-model-review` takes the model and
  effort proposal. dubplate tracks its side as BACKLOG #109.
- 2026-11-10: proposed, from an initiatives session that ran the audit at Geoff's request.
- 2026-11-10: active. Geoff accepted every recommendation in the plan and asked for a redesign of
  the Approval Queue's interface, with anchored notes on any content, including a PR's.
- 2026-11-10: Geoff approved the packet redesign design as written. No pass is planned yet. Pass 1
  waits for the setup-tooling run in the workstation repo to finish. Pass 2 starts with the merge
  binding in `approval-queue`, and its plan reads backlog items #59 and the lost packet decisions
  filed there on 2026-11-10.
- 2026-11-10: Geoff ruled that Fable 5.2 writes the packets, since the brief is Anthropic's guidance
  for that model. A Fable run of the writing test is recorded. The planning session for Pass 2 has
  its prompt in `plans/2026-11-10-pass-2-planner-prompt.txt` and is not launched.
- 2026-11-10: Geoff ruled that this record stays local for now. The branch `workstation-refinement`
  is not pushed. The findings for `dev-speed` and `monthly-model-review` are not written into those
  records, which are public. A session that needs them reads this worktree.
- 2026-11-10: Pass 1 is planned in `plans/2026-11-10-pass-1-workstation-plan.md`, on the local
  branch `workstation-refinement-pass-1` (the Pass 2 planner held the shared worktree). It goes to
  `conductor-dotfiles`, which launches `dotfiles-refinement-1` once no cairn-cms setup-tooling
  session is working. Pass 2b branches after Pass 1 merges.
- 2026-11-11: Passes 1 and 2 are merged, and Pass 2's cutover is live on pavilion: a merge after an
  approve runs through `approval-queue merge`, and Survey 1.6.0 is released. The Pass 1 plan branch
  is merged into `workstation-refinement`, so this branch holds the whole record. Pass 3 is designed
  in `specs/2026-11-10-pass-3-process-design.md` (approved 2026-11-11) and planned in three
  `plans/2026-11-10-pass-3-*-plan.md` files. Its three pull requests (`glw907/survey#11`,
  `glw907/standards#18`, `glw907/workstation#228`) wait on Geoff in one close packet, Approval
  Queue item `20261111T110107-1555301`, queued by session `start-claude-session`. A session that
  finds no one waiting on it runs `approval-queue collect <id>` and follows the packet's steps.
  Nothing merges and Survey 1.7.0 is not released before his approve. The stack pilots are designed in
  `specs/2026-11-10-stack-pilots-design.md` (approved 2026-11-11) and are planned after Pass 3
  merges. thinkpad-x1 still owes one pull-and-restow step for Pass 2.
- 2026-11-11: Pass 3 is merged and live on pavilion (`glw907/survey#11`, `glw907/standards#18`,
  `glw907/workstation#228`, approved in item `20261111T110107-1555301`), and Survey 1.7.0 is
  released. The stack pilots are planned in two `plans/2026-11-11-stack-pilots-*-plan.md` files.
  Geoff approved `specs/2026-11-11-stack-pilots-amendment.md` in item `20261111T114035-1622056`:
  the Go skill moves two sections into references unchanged, the `check-drift` lint finding is left
  and filed, and a fresh session, `conductor-workstation-refinement`, conducts both passes from
  `plans/2026-11-11-stack-pilots-conductor-prompt.txt` and reports to `start-claude-session`.
- 2026-11-11: the language-server pilot's before figure. Over the 30 days to this date, sessions in
  the TypeScript and Svelte repos (cairn-cms, phonebook, ecxc-ski, 907-life, aksailingclub-org,
  cairn-pub) made 9,594 Bash calls that start with `grep` or `rg` across 986 sessions: a mean of
  9.7, a median of 0, and 418 sessions with at least one. Sessions in the Go repos (poplar,
  dubplate) made 70 across 4 sessions, a mean of 17.5. No session made an `LSP` tool call. A
  session is one top-level transcript under `~/.claude/projects/` for the repo or one of its
  worktrees, with its subagent transcripts counted in. `research/tools/grep_measure.py` reruns it.
  The read after 14 days is due on or after 2026-11-25, counted from the installs.
- 2026-11-11: both stack pilot passes are merged under D1, each with a digest line and no packet:
  `glw907/standards#19` (`896f819`) and `glw907/workstation#229` (`2362886`). Measures at the merge:
  the Go skill is 1,394 words (from 2,147), the cobra description 484 characters (from 720), and a
  small terminal edit takes one screenshot. On pavilion the TypeScript and Go language servers are
  installed and answer an `LSP` call, and the Playwright server is pinned at 0.0.85.
  `conductor-workstation-refinement` conducted both and has ended.
- 2026-11-11: the Svelte language server is removed (workstation `f87a952`, backlog #71 there).
  mise 2026.11.6 refuses `svelte-language-server@0.18.6` on a trust downgrade for `svelte@4.2.20`,
  which has no provenance attestation while the earlier `svelte@5.0.0` has one. The session added
  no trust exception. Bringing the server back waits on a server release built on Svelte 5 or on
  Geoff's ruling on a version-scoped exception.
- 2026-11-11: backlog items are filed as one local, unpushed commit in each of poplar (#79),
  dubplate (#128), ecxc-ski (#42), 907-life (#6), aksailingclub-org (#13), and servers (#66, the
  Fastmail rollback removal, on or after 2026-11-21). **Owed:** cairn-cms had a live session, so
  its two items are not filed: allow serial test runners in `tool/.golangci.yml`, and move the
  docs fact-checker to Sonnet. thinkpad-x1 owes one command, which carries Pass 3 and the pilots.
- 2026-11-11: the conducting session, `start-claude-session`, cleaned up and closed at Geoff's word.
  Every executor and conductor of this initiative has ended. Their worktrees and branches are
  removed, including `refinement-1` and `pass-2b` in the workstation repo and the Pass 1 plan
  worktree and branch of this record. `approval-queue-pass-2a` is idle in its worktree of the
  `approval-queue` repo with its work merged, and it is left for Geoff to stop.
- 2026-11-11: found and filed in the workstation backlog (`7a62abe`): #72, `claude-launch-guard`
  matches a plan only under `docs/plans/`, so a launch from a plan in this record went unchecked,
  and #73, `docs/STATUS.md` is 95 lines against the 60-line cap. Found and not filed: the queue
  refuses a close or stop packet that names no pull request, so a stop with none went to Geoff as
  a design amendment (the `approval-queue` checkout was not this session's to edit); the `dotfiles-pass` path map names `claude/.claude/workflows/**`, a
  directory that does not exist; `907-life-legacy` is archived, so it did not take
  `delete_branch_on_merge`.
- **Owed, thinkpad-x1.** One command carries Pass 3 and the pilots:
  `git -C ~/.dotfiles pull --ff-only && cd ~/.dotfiles && stow -R bin claude && brew install gopls
  && mise install && { claude mcp remove -s user playwright || true; } && claude-tooling-sync apply
  && claude plugin install typescript-lsp@claude-plugins-official && claude plugin install
  gopls-lsp@claude-plugins-official && claude-tooling-sync verify`. Check: `verify` is clean,
  `command -v gopls typescript-language-server` prints two paths, and `command -v
  claude-clock-stop` prints nothing. The laptop's first session after it still runs the Pass 2
  queue rebuild in the workstation repo's `docs/STATUS.md`.
- **Open for Geoff:** whether this record is published; whether the `dev-speed` and
  `monthly-model-review` findings go into those public records; the reminder-hook row of the plan;
  and the scratch at `~/Projects/cairn-scratch` and `~/.claude/jobs/1f0ec485/tmp/`, which this
  session did not make and did not remove.
- **Next:** the freeze (D6, removals only) runs to 2026-12-11. On or after 2026-11-25, a fresh
  session launched with `plans/2026-11-25-measure-read-prompt.txt` reads the language-server
  pilot's measure against the design's table and reverts the pilot if it did not move. The other
  pilots were read at their merges. `initiative.yaml` stays `active` until that read and the owed
  items are done.
  On 2026-11-11 Geoff lifted the freeze for the `unattended-rounds` overhaul alone (queue packet
  `20261111T161236-2074074`). Each of its pull requests carries a `Round:` line, so the rerun of
  the measuring scripts on 2026-12-11 can count them apart.
