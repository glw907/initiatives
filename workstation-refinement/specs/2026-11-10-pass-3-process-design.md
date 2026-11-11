# Pass 3: a shorter pass process and standing instructions

Initiative: workstation-refinement

## Brief

This design cuts what a session loads to run a pass from about 18,300 words to about 7,300, and approving it lets this session plan and launch the three passes that build it. It builds the "Pass 3: process" table of the refinement plan, which you accepted on 2026-11-10 with decisions D2 and D4. Nothing merges on this approval. The three pull requests come back to you in one close packet, with the new text of `pass-core` and your global `CLAUDE.md` in it.

### What changes

- `pass-core` shrinks from 5,716 words to 1,500. Its executor, planner, and conductor rules move to three reference files, and a session reads only the one for its role.
- Your global `CLAUDE.md` shrinks from 200 lines to 120 or fewer. Every rule of yours stays or moves to the file that uses it. Three change as D1, D2, and D4 already decided.
- A check in the workstation gate fails when either file, or a reference, passes its cap.
- Reviews follow the pass's class. An ordinary pass gets one whole-branch review at close, a runner pass adds one plan review, and an auth-data pass adds the security read. The review of each auth-data commit and the three-lens plan review end.
- The clock-stop hook retires. A task that runs past twice its estimate writes a line in its pull request and goes on.
- A conductor runs only when a design asks for one. Otherwise the executor closes the pass itself.
- Closing a pass removes its merged worktree and branch.
- A direct change may add one allow rule, for a gate or test command you name.
- Planning misses are fixed once a month, in a prune that removes a line before it adds one.
- Plans, pull request bodies, and skills are checked by the two save hooks only. The prose reviewer runs on published pages.
- `claude-tooling-sync verify` reports an auto-mode entry whose initiative is done.
- The writing-voice output style shrinks from 1,021 words to about 600.

### If you approve

1. This session writes one plan for each repo (Survey, standards, workstation), has each reviewed once, and commits them to the local record. This approval covers planning without you.
2. It launches the Survey and standards executors when their plans are reviewed. The workstation executor waits for Pass 2's cutover, since both edit `pass-core`.
3. You sign in to Claude Code again before 2026-11-14. The step is under "Pre-flight".
4. Each pass opens one pull request. All three reach you in one close packet, and nothing merges before you approve it.
5. Survey 1.7.0 is released at that merge, as a tag and a GitHub release on a public repo.
6. The backlog edits from the sweep below land on the workstation pass's branch.

### Decide: How far the output style shrinks

The plan says the output style loses the rules the hooks enforce. The two prose hooks run only when a file is saved, so they never see a chat reply, a commit message, or a pull request body. Removing those rules would leave that text with no rule at all.

Source: `claude/.claude/settings.json` registers `vale-hook` and `tellgrader --hook` on `Write|Edit` only.

- Keep one line for each tell and cut the rest, to about 600 words (recommended)
- Remove every rule a hook enforces, as the plan says, to about 350 words
- Leave the output style as it is, and skip the Survey release

### Decide: What the 9,000-word goal counts

The plan's goal is a standing load of 9,000 words or fewer, down from 22,500. The audit reached 22,500 by adding the files that every role in a cairn pass loads, and no one session loads them all. Under this design an executing session loads about 7,300 words and a planning session about 13,000. All the files together come to about 17,000. Going lower means cutting cairn's two pass guides, which another initiative owns, and the brainstorming skill, which is vendored from upstream.

- Count the executing session, which meets the goal (recommended)
- Add a later pass that trims cairn's two pass guides and replaces the vendored brainstorming skill

### Worth knowing

The close comes to you as a packet even though D1 would let these pull requests merge themselves, because they rewrite your standing instructions. Sessions that are mid-pass when it merges keep working: every `pass-core` heading that a committed launch prompt cites stays in place, and each changed rule loosens what they were told. No guard changes. The secret, merge, and launch guards stay as they are.

### Standing answers

The run decides these six cases without you.

1. A plan whose path minutes pass twice the estimate below stops, and the question reaches you as a packet. No ceiling is raised in advance.
2. A reference file that cannot hold its rules inside its cap may pass it by up to 20 percent, with the new figure set in the check and recorded in the pull request's `## Decisions`. The caps on `pass-core` (1,500 words) and `CLAUDE.md` (120 lines) never rise.
3. An edit to `claude/.claude/settings.json` that auto mode refuses becomes a command for you in the close packet, as Pass 1 did. The executor goes on with the rest.
4. A role check that fails (see "The end-to-end check") is fixed in the file and run again, up to three rounds for each role. A question still failing after that is listed in the pull request and raised in the close packet.
5. If a session that opens a `.svelte` file does not load the new path-scoped rule, its text goes into the `site-pass` and `cairn-pass` adapters instead.
6. The workstation executor's launch waits for Pass 2's cutover with no ceiling. A waiting session spends nothing.

### Pre-flight

One step is yours, and it is not specific to this pass.

- **[you: sign in again]** Every `claude -p` run tonight printed "this sign-in can end at any time from now until 2026-11-14". In a Ptyxis terminal, run `claude auth login` and finish the sign-in in the browser. Check: `claude -p "say ok" --model haiku` prints no line that starts with "Warning: this sign-in". Whether signing in again interrupts a running session was not checked.

Permissions checked: every task writes repo files in a pass worktree. Pass 1's two `claude --bg` Sonnet probes on 2026-11-10 applied edits to `claude/.claude/settings.json` (an added and a deleted allow rule, a deleted `autoMode.allow` entry, a hook `timeout`, a deleted key), `claude/.claude/CLAUDE.md`, and `pass-core`, and refused only a deleted deny rule. This pass deletes one hook registration, which no probe covered, so standing answer 3 covers a refusal. It adds no allow rule and no auto-mode entry, and it deletes no deny rule. No task reads a credential or writes a store. The three main checkouts (`~/.dotfiles`, `~/Projects/standards`, `~/Projects/survey`) are trusted workspaces. Both audits (`/doctor prompt-audit` and `/skill-doctor`) ran under `claude -p` tonight, so neither needs you.

The close packet will carry one more step for you: on thinkpad-x1, pull the workstation repo and apply the tooling.

### Estimate

The three passes come to 140, 55, and 25 path minutes for workstation, standards, and Survey. Each figure is the sum of the draft tasks on its longest chain, scaled by 0.7. That is the ninth-decile ratio of actual to planned path minutes in the workstation passes `pass-report` has scored, where the median is 0.3.

### Models

The workstation executor runs on Opus at medium, and the other two on Sonnet at medium. The workstation pass writes the wording every later session obeys, which is judgment work under your rule that Sonnet takes reads and mechanical edits. Planning runs on Opus at high and each review on Opus at medium, as `pass-core` sets.

### Where each CLAUDE.md section goes

All sixteen dated rulings in `CLAUDE.md` stay, in this file or in the file named here, and each keeps its date.

| Section | Lines today | After |
| --- | --- | --- |
| Work autonomously until done | 6 | Stays |
| The pass process lives in `pass-core` | 6 | Stays. "The design in chat" becomes "the design packet", which the prompt audit found in conflict with your ruling of 2026-10-28 |
| Search before you spelunk | 7 | Stays, without the pointer to the archive doc |
| One executor per worktree | 9 | Two lines that name a new script, `claude-worktree-busy`, which runs the four checks. `engine-consult` cites the script in place of its copy |
| Machine environment | 16 | Stays, tightened. The kitty note goes, since the `tui-visual-verify` skill carries it |
| Sysadmin preferences | 14 | Stays, tightened |
| Calm desktop | 6 | One line under Sysadmin. The detail is already in `bluefin-admin.md` |
| Dotfiles management | 14 | Stays, tightened. The tool-language rule keeps its three lines |
| Git conventions | 6 | Stays |
| Dependencies | 6 | One line that names the `standards:dependency-upgrade` skill, which holds the rule |
| Cloudflare and API-first | 10 | Stays, tightened |
| Secrets | 15 | Stays whole. Wording changes only where two sentences say one thing |
| Other workstation services | 8 | Stays, tightened. "Fastmail is retired" goes |
| Claude tooling and the DaisyUI-first rule | 9 | The tooling line stays. DaisyUI-first moves to a path-scoped rule that loads when a session opens a `.svelte` file |
| cairn-family work | 8 | Moves to the same path-scoped rule. The render read before a deploy is already in `site-pass` |
| Claude Code agent usage | 7 | Stays |
| A rule lives where it executes | 4 | Joins the tooling line |
| Compact instructions | 6 | Stays, without the clock file |
| Multi-agent workflows | 6 | Stays |
| Pass-scoped sessions | 6 | Joins the pass process section |
| Process proportionality | 15 | Stays, tightened |
| Writing voice | 14 | Six lines. The cairn docs-voice path moves to the `writing-voice` skill, which routes each audience |

### Where each pass-core ruling goes

No ruling is dropped. Three change under decisions you already made, and the incident stories beside the rulings go while each rule and its date stay.

| Ruling (line today) | After |
| --- | --- |
| A design is approved in a packet, never in chat (2026-10-28, `:32`) | `pass-core` |
| A design that adds infrastructure weighs Cloudflare against the Hetzner servers (2026-10-22, `:38`) | Planner reference |
| Every design runs the scoped backlog sweep (2026-10-27, `:38`) | Planner reference, one line. The `backlog-sweep` skill holds the method |
| A backlog round takes its scope from the sweep and lists each drop (2026-10-25, `:38`) | Merged into the line above. The skill already requires the reason |
| A stop with no standing answer still stops (2026-10-12, `:65`) | Planner reference |
| Past a count cap, the run goes on while each retry fixes a traced cause (2026-10-19, `:73`) | Planner reference, stated once. The copy in the plan review lens goes |
| Path minutes set the stop, never the sum (2026-10-12, `:82`) | Merged. `running-passes` "Plan" already says it. The return to you at twice the design's estimate stays in the planner reference |
| Every permission is gathered up front in `## Pre-flight` (2026-11-01, `:86`) | Planner reference |
| Ask for the permission up front (2026-10-31, `:388`) | Merged into the line above, as the same rule |
| Direct changes (2026-10-17, `:104`) | `pass-core`, with the one allow rule added |
| An executor is named `<project>-<pass>` (2026-10-12, `:144`) | `pass-core` |
| A runner or auth-data planner hands the pass to a conductor (2026-10-12, `:147`) | Changes: a conductor runs when the design asks for one. Conductor reference |
| A test never cuts a release candidate (2026-11-09, `:240`) | Planner reference, with the link to the changesets doc |
| An executor takes its conductor's messages as instructions (2026-10-20, `:280`) | Conductor reference, and one line in the executor reference |
| No follow-up reaches you as a separate item (2026-10-11, `:312`) | Merged. `approval-packet` "Follow-ups" already says it |
| A pass that merges its pull request sends nothing (2026-10-11, `:320`) | Changes under D1, as Pass 2 writes it |
| An ordinary pass merges itself (2026-10-17, `:325`) | Changes under D1, as Pass 2 writes it |
| A hand-over takes no pull request and no packet (2026-10-11 and 2026-10-31, `:434`) | `pass-core` |
| The clock stop (the whole section) | Changes under D2. The section and the hook go |
| `EnterWorktree` once (servers-foundation, `:174`), the armed timer (Pass 5, `:371`), workspace trust (2026-11-10, `:394`) | Each rule stays in its reference. The story goes and the date stays |

### What each role loads

An executing session loads about 7,300 words where it loads about 18,300 today.

| File | Today | Cap after |
| --- | --- | --- |
| Global `CLAUDE.md` | 1,761 words, 200 lines | 120 lines, about 1,100 words |
| `pass-core` `SKILL.md` | 5,716 | 1,500 |
| `pass-core` executor reference | none | 900 |
| `pass-core` planner reference | none | 900 |
| `pass-core` conductor reference | none | 500 |
| `standards:spec-plan-review` | 1,200 | 600 |
| `standards:plan-reviewer` agent | 1,264 | 1,300 |
| Writing-voice output style | 1,021 | 600 |

Both figures use cairn-cms, the largest case. Today's adds `CLAUDE.md` (1,761), the cairn-cms `CLAUDE.md` (1,091), `pass-core` (5,716), `running-passes` (937), the adapter (368), cairn's pass guide (980), the `approval-packet` skill (1,753), and the brief register (5,713). The new figure takes the first six at their caps, adds the executor reference, and replaces the register with the brief skeleton and one pull request exemplar, about 410 words read by line range. An executor that sends a packet also loads the `approval-packet` skill, under 900 words after Pass 2, and the register's packet section, which Pass 2 is rewriting and whose size is not set. The planning figure adds the planner reference, the brainstorming skill (1,778), `backlog-sweep` (770), `spec-plan-review`, the packet skill, and the register's rules and brief contract (1,880). The `plan-reviewer` agent sits at its size today, so an item goes in only when one comes out.

A new script, `claude-pass-load`, prints the figure for each role, and the gate fails when the executor's passes 9,000.

### Backlog sweep

The scoped sweep read the workstation backlog at `7e05869` and folds eleven items into the pass, one of them in part.

| Item | Verdict | What the pass does |
| --- | --- | --- |
| #68 | reword, fold part | The clock-stop removal also deletes `~/.local/state/claude-clock-stop/` (2 minutes). The rest of the item stays open |
| #9 | fold | The guards doc and the executor and conductor endings release the lid-switch hold (5) |
| #27 | fold | After `claude --bg`, the launcher reads the job's state for a prompt it is waiting on, and stops a stray session (5) |
| #25 | fold | One sentence in the planner reference (4) |
| #47 | fold | A design names the published practice and vendor docs it took (3) |
| #44 | reword, fold | A conductor checks its row in `claude agents --json` (4) |
| #42 | reword, fold | A plan review item on deletion targets that are symlinks outside `--add-dir` (3) |
| #15 | reword, fold | The probed list of refused git forms in a pair, with the `node` computed path (3) |
| #66 | fold | Two cuts in the output style, in Survey (8) |
| #61 | fold | The prose reviewer flags an em dash only when spaced or overused (3) |
| #62 | reword, fold | One line in the `site-implementer` agent (2) |
| #63, #8, #38, #39, #57 | keep | Each still holds and is outside the pass's files. Each gains today's sweep stamp |
| #12 | reword, keep | Cut to what is left, with the stamp |

Pass 2b already covers #67, #49, #50, #59, #58, #23, #14, #13, and #11. The backlog holds 47 open items and one lacks a stamp from the last 90 days, so no full sweep is due. The standards and Survey backlogs hold no item tagged for this initiative or naming a file these passes change.

### The end-to-end check

Three fresh Sonnet agents, one for each role, read only what that role loads and answer ten fixed questions against a key. The questions are the ones a session gets wrong when a rule is lost, such as who merges an auth-data pull request, what a task does past twice its estimate, and when a conductor exists. A role passes at ten of ten. The pull request body also carries a ledger that maps every dated ruling in the current `pass-core` and `CLAUDE.md` to its new file and line, and `claude-pass-load` prints the executor's figure at 9,000 or fewer.

### Out of scope

The pass changes no guard, no merge command, and nothing in the `approval-queue` repo.

- cairn's two pass guides and the cairn-cms `CLAUDE.md` belong to cairn's initiatives.
- The vendored brainstorming skill stays as upstream ships it.
- `/skill-doctor` lists nine other standards skills with no use on record. They stay, since site content work is rare and not gone.
- The existing auto-mode entries keep their text. `verify` reads their initiative from the plan paths they name.
- The stack pilots are the next design.

## Technical notes

### Passes and order

| Pass | Repo | Launch from | Model | Class | Path minutes |
| --- | --- | --- | --- | --- | --- |
| `survey-refinement-3` | `glw907/survey` | `~/Projects/survey` | `sonnet`, `medium` | `runner` | 25 |
| `standards-refinement-3` | `glw907/standards` | `~/Projects/standards` | `sonnet`, `medium` | `runner` | 55 |
| `dotfiles-refinement-3` | `glw907/workstation` | `~/.dotfiles` | `claude-opus-5-5`, `medium` | `runner` | 140 |

This session (`start-claude-session`, the initiative's conductor by Geoff's word of 2026-11-10) launches the three, sends the close packet, and merges. No `conductor-<project>` session takes part. The Survey and standards passes have disjoint files and run together. The workstation pass vendors the Survey branch, so it starts after the Survey executor reports PR-ready, and after `conductor-approval-queue` reports Pass 2's cutover done. Before the standards launch, `~/Projects/standards` moves from the stale branch `agent-first-1` (clean) to `main`.

Merge order at close: Survey, then the Survey 1.7.0 release, then standards, then workstation with its `## Before merge` step, per the `survey` skill's "Releasing a change" as Pass 2b leaves it. The standards plugin updates from `main`, so the standards merge is live for new sessions at their next plugin update.

### Files

Survey: `skills/survey/writing/writing-voice.md` (the trim under the first decision, #66's two cuts, and the garbled em-dash sentence at `:27` that the prompt audit found), `package.json`, `CHANGELOG.md`.

Standards, all under `plugins/standards/`: `skills/spec-plan-review/SKILL.md` (depth by class, per the table below), `agents/plan-reviewer.md` (cap 1,300, #42's item with one item removed to make room), `skills/running-passes/SKILL.md` ("Clock": a task past twice its estimate is noted in the pull request and the run goes on), `skills/dependency-upgrade/SKILL.md` (the whole dependency rule, if any part is missing), and `skills/vhs-cli-demos/` (removed, never used). At the repo root: `scripts/check-skill-lines.sh` (word caps for the two capped files) and `tests/`.

Workstation:

- `claude/.claude/CLAUDE.md`, per the section table.
- `claude/.claude/rules/cairn-family-ui.md`, new, with `paths` for `**/*.svelte`: DaisyUI-first and the visual-fidelity rule.
- `claude/.claude/skills/pass-core/SKILL.md` and `references/{executor,planner,conductor}.md`, plus `references/planning-samples.md` holding the two quoted Anthropic samples that a planning dispatch cites by path.
- `claude/.claude/skills/{cairn-pass,site-pass}/SKILL.md` and `.claude/skills/dotfiles-pass/SKILL.md`: shared conventions a dispatch cites by path and lines, and the clock-stop entry out of the path map.
- `claude/.claude/skills/{engine-consult,writing-voice,log-project,claude-infra}/SKILL.md`: the one-executor script, the cairn docs-voice route, one record commit per pass, and prose review by kind.
- `claude/.claude/agents/{prose-voice-reviewer,site-implementer}.md` (#61, #62).
- `claude/.claude/docs/{unattended-work-guards,claude-tooling}.md` (#9, the clock references, the prose reviewer's scope).
- `claude/.claude/settings.json`: the `claude-clock-stop` PostToolUse registration removed.
- `bin/.local/bin/claude-clock-stop` removed; `claude-worktree-busy`, `claude-pass-load` new; `claude-context-budget` (line cap 200 to 120, the skill word caps); `claude-tooling-sync` (`verify` reports stale auto-mode entries, with a map in `claude/.claude/tooling/` for an entry that names no record path).
- `docs/model-review/prompt.txt`: the monthly prune step.
- `claude/.claude/skills/survey/**` and `claude/.claude/tooling/vendored-skills.json`: Survey 1.7.0 vendored, and the `vhs-cli-demos` row out.
- `tests/**`, `BACKLOG.md`, `docs/STATUS.md`.

### Reviews by class

| Class | Before code | During | At close |
| --- | --- | --- | --- |
| `ordinary` | None. The plan's `Reviewed:` line says so | None | One whole-branch `standards:diff-reviewer` |
| `runner` | One `standards:plan-reviewer` read | None | The same |
| `auth-data` | One `standards:plan-reviewer` read | None | The same, and one `standards:web-auth-security-reviewer` read |

`claude-launch-guard` needs no change: it requires the `Reviewed:` line and that the session can see the plan-review agent, and both hold for an ordinary plan.

### How each mechanism fails

- **Cap check.** `pass-core` `SKILL.md` over 1,500 words, a reference over its cap, `CLAUDE.md` over 120 lines, or the executor's load over 9,000 words: the gate fails and names the file and the count.
- **Worktree removal at close.** The session that merges runs `git worktree remove` and `git branch -d` with no force flag, after the pull. A dirty tree, an unmerged branch, or a live session in the worktree leaves it in place with one report line. An executor that merges its pull request leaves through `ExitWorktree` with removal. The plan lists the repos that run passes and turns on GitHub's `delete_branch_on_merge` for each, so the remote branch goes at the merge.
- **`claude-worktree-busy <path>`.** Exit 0 when free. Exit 1 when a process's command line holds the path, a session in `claude agents --json` has it as its directory, or the tree holds an uncommitted change made in the last 60 minutes. It prints the check that hit.
- **Estimate line.** At a task's end, an actual over twice the estimate adds one line to the pull request's `## Decisions`, from commit times. No file is written and nothing stops.
- **Direct-change allow rule.** One `permissions.allow` rule, for a gate, fast-lane, or test command the repo's adapter names, at Geoff's request naming the command. The reply quotes the rule. A second rule, an `autoMode` entry, or a change to a deny rule is a pass.
- **Monthly prune.** The monthly model review reads the month's `## Planning misses` and edits the planner reference and `plan-reviewer`. Both sit at their caps, so the cap check refuses an addition that removes nothing.
- **Stale auto-mode entry.** `verify` prints one line for an entry whose record is `done` or `withdrawn` and still exits 0. An entry with no known record is listed as unknown. Removing an entry stays a change Geoff approves.
- **Record commits.** A pass writes its initiative record once, when the planner commits the design, plan, and prompts. A mid-run ruling goes in the pull request's `## Decisions`, and a status change goes through `log-project`.
- **Polish loop.** Rounds are commits on one branch and one pull request, with one whole-branch review after the last.
- **Dispatch prompts.** Convention text over ten lines is cited by path and line range, never pasted.

### Before picture

`research/2026-11-10-pass-3-before/` holds tonight's `/skill-doctor` and `/doctor prompt-audit` reports. The prompt audit's first finding is wrong (`/skill-doctor` is a built-in command and ran). Its second and fourth are folded above. Both run again on the pass branch before PR-ready.
