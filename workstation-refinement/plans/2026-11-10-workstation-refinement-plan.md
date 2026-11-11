Initiative: workstation-refinement

# Workstation refinement plan

Status: approved on 2026-11-10. Geoff accepted every recommendation in "Decisions for Geoff" and
widened pass 2 to a redesign of the Approval Queue's interface. The evidence for each figure is in
`../research/2026-11-10-audit.md`.

## Where the cost is

The audit ranks the levers, and the plan follows that order.

1. Session length and waiting. The top 10% of sessions hold 91% of main-loop cache reads.
2. Subagent volume and model. Subagents take 46% of turns, and 69% of those run on Opus.
3. Process weight. A `runner` pass loads 22,500 words of instruction and 8 to 11 review dispatches.
4. Failures that are not defects: denied calls, replayed gate failures, refused packets.
5. Static context. Configuration controls about a third of it, so trims here save the least.

Hook latency is not on the list. Hooks cost about 60 ms per Bash call.

## How the work lands

dubplate's review found that process landings displaced product work for a month, because each one
cost a product repo a worktree, several gates, and a packet. This plan lands in three passes and a
set of pilots, and it runs no pass in a product repo.

| Step | Repo | Shape |
|---|---|---|
| Pass 1: fixes and settings | workstation | One `runner` pass: one branch, one PR, one packet |
| Design sitting | initiatives | One design for passes 2 and 3, read by Geoff once |
| Pass 2: Approval Queue | approval-queue, workstation | One pass per repo, the merge binding first |
| Pass 3: process | workstation, standards | One pass per repo |
| Stack pilots | workstation; riders elsewhere | Small changes, each measured before it stays |
| Freeze | all | 30 days of removals only, then the baseline is measured again |

Deleting a dead file or a stale sentence is a direct change and needs no pass. A repo-side item
rides that repo's next product pass.

## Pass 1: fixes and settings

Pass 1 removes failures and noise. Decision D3 set its session values.

### Gate wrapper

| Change | Evidence |
|---|---|
| A nested `cairn-run-gate` call runs its command directly, under an exported marker | A nested call blocked for 70 minutes in dubplate |
| A failed run whose log shows golangci-lint's lock message is not kept for replay | A contention failure replayed until `--fresh` |
| A preflight names `npm ci --prefix web` when `web/node_modules` is missing, before queuing | Four of dubplate's six failures ended within 30 seconds |
| The workstation `gate.sh` forwards `--fresh` | It forwards no arguments today |
| The default output is short, with the full log on disk | Sessions pipe gates into `tail` to trim output |

### Hooks

| Change | Evidence |
|---|---|
| `claude-tail-guard` passes `--records`, `--receipt`, and `--dry-run` forms | Two sessions lost turns to those today |
| `claude-tail-guard` strips the pipe and lets the call run, if the rewrite passes auto mode | 597 denials, each a lost turn |
| `tellgrader --hook` prints nothing when it has no finding | 738 of 1,156 outputs had none |
| `vale-hook` reports errors only | 550 advisories |
| The approval-queue reminder shrinks to one line and runs only on `gh pr create` | 927 bytes on each of 488 fires |
| `claude-clock-stop` reports once per task | 360 repeats in one session |
| The SessionStart hook gets a timeout and loses its shell-environment block | No timeout; 485 bytes a session |
| `claude-secret-guard` names the fixture marker first | About 90 of 105 blocks were fixtures or docs |

The merge, launch, secret, and pass guards keep their matchers. Narrowing them with `if` saves CPU
and little time, and its match on compound commands is unverified.

### Permissions and settings

| Change | Evidence |
|---|---|
| Delete the stale one-off allow rules in the initiatives clone's local settings | Broad rules left from October |
| Delete about 30 dead and 10 redundant allow rules, and two redundant deny rules | Permissions audit |
| Delete the two auto-mode entries for finished work and the three copied defaults | Permissions audit |
| Drop the bare `WebFetch` allow rule, so the classifier reviews fetches again | It skips the exfiltration check |
| Add allow rules for `cairn-run-gate` and `bash scripts/gate.sh`, after testing the lane prefix | About 2,000 gate calls a month reach the classifier |
| Remove `skipDangerousModePermissionPrompt` | Nothing launches in that mode |
| Track `model` and `modelSettings` in the tracked settings file | They exist only in the live file |
| Rerun `claude auto-mode critique` until it reports | It printed nothing twice |

The auto-mode entries about merges stay until pass 2 lands the merge binding. Deleting them first
would remove the only description of the intended gate.

### Sessions and models

These are settings and two rewritten rules. D3 set the values: a 200K compaction window, `medium`
effort, and Sonnet for conductor and waiting sessions.

| Change | Evidence |
|---|---|
| Set a compaction window for Sonnet, and lower all three windows | Five sessions passed 800K; Sonnet has no window |
| Return the Fable default effort to `medium` | Anthropic's documented default for everyday work |
| Rewrite "Initiative-scoped sessions": one session per pass or hand-over, with state in STATUS | 47 sessions passed 400K |
| A session that only waits arms no wakeup and no Monitor | 24 to 47 turns per overnight wait |
| A conductor waits on executors with `notify_when_idle` | About ten watch re-arms in one day |
| Rewrite "every dispatch names a model": reads on Sonnet, judgment on Opus | 1,113 of 2,542 dispatches named Opus |

### Removals

Each of these is a direct change.

- The Fastmail script, flatpak entry, bootstrap steps, and allow rule.
- `claude-wf-guard`, which nothing references.
- `ratchet.py`, its tests, and its legs in `check.sh` and pre-commit. Its baseline has been empty
  since 2026-10-11.
- The `vhs-cli-demos` skill. It lists with no description, and `vhs` is not installed.
- The superpowers references, and the `code-review`, `code-simplifier`, and `skill-creator` plugins
  where a built-in covers the same job.
- Unused connectors. Calendar and Drive had no calls and go. Gmail goes too, on Geoff's word. The
  deprecated Cloudflare connector had 76 calls and moves to its successor.
- `daisyui-blueprint` moves to project scope in cairn-cms. It had three calls and loads its
  instructions everywhere.

### Disk

A dry run lists the 171 merged cairn-cms worktrees and the phonebook ones. Geoff reads the list, and
the removal skips any worktree that is dirty or has a live process. The standing fix is the close
step in pass 3.

## Pass 2: Approval Queue

The queue stays. Its history shows which hand-overs Geoff changes, and the pass fits the tool to
that.

### What reaches the queue

| Hand-over | Today | Proposed | Evidence |
|---|---|---|---|
| A design, plan, or pre-launch item | Blocks | Blocks | 10 of 40 changed |
| A part that meets an ask rule | Blocks | Blocks | 18 of 160 asks overridden |
| A PR on an `auth-data` path, or with `## Before merge` | Blocks | Blocks | Non-goal |
| A PR with no ask, a green gate, and an accepted review | Blocks unless `ordinary` | Self-merge and a digest line | 2 of 87 changed, both product notes |
| A record of a merge already done | Blocks | Digest line | 35 packets |
| A direct change | Skips | Skips | No change |

Geoff accepted the fourth row (D1). The digest is a board section that he reads when he chooses,
and each line can be reversed with a note.

### Changes to the tool

The changes are listed in build order.

1. Add `approval-queue merge <id>`. It runs each approved merge at its logged head and stops at the
   first failure.
2. Make `claude-merge-guard` deny a bare `gh pr merge` that has no approve line or digest marker.
3. Replace the `gh pr merge` allow rule with one for the new command, and delete the merge prose.
4. Build routine rows in the CLI from each PR's head, checks, review verdict, and diff size.
5. Wait for pending checks with a cap where the command refuses them today.
6. Add the digest lane for records and self-merged PRs.
7. Add a detached hand-over, so a session can end and a fresh one collect the decision.
8. Split the brief register into a short exemplar for packets with no ask and the ask rules.

Steps 1 to 3 close the gap between the prose and the tool. Step 7 is the largest saving on the
session side. Step 8 removes about 8,000 tokens from more than half of hand-overs.

The docs kind, the single-`pr` kind, and the monthly decision review retire (D5). The docs kind's
anchored notes do not retire with it. They become the notes interface for every item, as the next
section says.

### Interface redesign

Geoff asked on 2026-11-10 for three things beyond the list above.

- A simpler interface, shaped by how the history shows he uses the queue.
- A wider anchored-notes interface in the manner of Google Docs comments, so a note on the passage
  it concerns is quicker than a comment at the end.
- Notes on any content in a PR.

The redesign gets a design of its own before pass 2 is planned:
`../specs/2026-11-10-approval-queue-redesign-design.md`. Steps 1 to 3 of the build order do not
wait for it, since they change no screen.

## Pass 3: process

Pass 3 is one design. Its measure is the standing load of a pass, which falls from 22,500 words to
9,000 or fewer.

| Change | Evidence |
|---|---|
| `pass-core` shrinks to 1,500 words, with one reference each for executor, planner, and conductor | An executor loads sections it never uses |
| Sections that restate `standards:running-passes` go | Pre-flight and standing answers appear in both |
| A lint fails the gate when `pass-core` or the user `CLAUDE.md` passes its cap | 2,070 words grew to 5,760 in a month |
| Reviews follow risk class (see the table after this one) | 4 to 11 Opus dispatches a pass |
| A polish loop runs on one branch and one PR, with one review at the end | 14 rounds ran as 14 PRs |
| Shared conventions live in the adapter, and a dispatch cites path and lines | 48 KB pasted into each of 11 dispatches |
| The twice-the-estimate stop writes a line in the PR, and `claude-clock-stop` retires | Estimates miss by 0.3 and 1.45 times |
| The one-executor rule gets one script and one home; the dependency rule lives in its skill | Three and four copies |
| Close removes the merged worktree and branch | 278 worktrees, 159 GB |
| A direct change may add one allow rule for a gate command | Today that needs a full pass |
| The planning-miss loop becomes a monthly prune that removes before it adds | The loop has no removal step |
| An initiative record takes one commit per pass | 961 commits in 30 days |
| The conductor role is opt-in, for unattended runs | It costs a second session |
| Prose checks narrow to the two hooks and one reviewer on published docs | Eight to ten layers check prose |
| An auto-mode entry names its initiative, and `verify` flags it once that initiative is done | Two stale entries outlived their work |

| Pass class | Before code | At close |
|---|---|---|
| `ordinary` | None | Whole-branch review |
| `runner` | One plan review | Whole-branch review |
| `auth-data` | One plan review | Whole-branch review and the security read |

Geoff accepted the review table (D4) and the change to the estimate stop (D2).

The user `CLAUDE.md` is rewritten in the same pass, to 120 lines or fewer. Sections that apply to
some repos move to path-scoped rules or to the skill that owns them. An absolute rule states its
scope and its reason, as Anthropic's Fable 5.2 guidance advises, and a caution whose reason has
passed goes. `/doctor prompt-audit` and `/skill-doctor` run before and after. The output style loses
the rules that the hooks already enforce.

## Stack pilots

Each pilot is small and stays only if its measure moves.

### SvelteKit, Workers, and daisyUI

| Change | Layer | Measure |
|---|---|---|
| Enable `typescript-lsp`; try `svelteserver` through a custom LSP entry | workstation | Bash `grep` calls per session |
| ~~Enable the cloudflare and `tui-design` plugins per project~~ Dropped by Geoff, 2026-11-10 (queue item `20261110T213118-454936`, ask 2): both stay at user level | workstation | About 1,500 tokens outside the site repos |
| Pin the Playwright server; try the Playwright CLI in one site pass | workstation | Tool calls and tokens for one check |
| Run `docs-fact-checker` on Sonnet against the docs evals | cairn-cms | Recall on the eval set |
| Remove dead hookify files and a duplicate server entry; align Node versions | site repos | None; cleanup |
| Trim the project `CLAUDE.md` files over 8 KB | each repo's next pass | First-turn context |

### Go and Bubble Tea

| Change | Layer | Measure |
|---|---|---|
| Install `gopls` and enable `gopls-lsp` | workstation | Bash `grep` calls; gate failures on compile errors |
| Move the house Go rules to a path-scoped rule, once worktree and subagent loading are tested | workstation, standards | Loads of `go-conventions` |
| Set `allow-serial-runners` in each `.golangci.yml` | poplar, cairn-cms | Lint failures on the lock |
| Accept `--fresh` in each repo's `gate.sh`, and allow the gate call | poplar | Classifier calls |
| Add a spot tier to `tui-visual-verify` for a small TUI edit | standards | Screenshots per verification |
| Shorten the cobra skill's description | standards | Listing size |

### Shell, Python, and servers

| Change | Layer | Measure |
|---|---|---|
| Add `--changed` and `--leg` lanes and per-leg timing to the workstation `check.sh` | workstation | Median gate time, 112 s today |
| Lint bash with `shellcheck` and `shfmt` | workstation | None; correctness |
| Split `bluefin-admin.md` and the Cloudflare inventory by topic | workstation | Tokens per sysadmin read |
| Retire the `mx-switch.sh fastmail` path, on or after 2026-11-21 with a decisions entry that Fastmail ended (Geoff, 2026-11-10, same item, ask 1) | servers | None; cleanup |

## Handed to other initiatives

`dev-speed` takes these as research, since it owns gate lanes and CI.

- The light lane's heap limit in cairn-cms: 75 runs died of it and 53 vanished.
- A second light-lane slot. Light gates queued for 27 hours in 30 days.
- The cairn-cms `test.yml` split. The theme steps are 44% of the job.
- The red visual suite in aksailingclub-org, at 16 of 27 runs.
- Per-leg timing in the gate records.

`monthly-model-review` takes the usage tables and the proposal in D3.

## Considered and left out

- Sandboxing for speed. Sandboxed commands still wait for classifier review here.
- Narrowing the merge, launch, secret, and pass guards. The saving is small and the match unproven.
- Recording tokens per pass in new tooling. The scripts in `research/tools/` run monthly instead.
- A bash conventions skill. `shellcheck` and `shfmt` say what it would.
- Removing the output style. It is the house voice; it only loses rules the hooks enforce.

## Decisions for Geoff

| | Decision | Recommendation |
|---|---|---|
| D1 | May a PR with no ask, a green gate, and an accepted review self-merge in every class but `auth-data`? | Yes, with a digest line |
| D2 | Does the twice-the-estimate stop still block? | No. It writes a line in the PR |
| D3 | Compaction window, default effort, and the model for conductor and waiting sessions | 200K, `medium`, Sonnet |
| D4 | Do reviews follow the risk-class table? | Yes |
| D5 | Retire the queue's docs kind, single-`pr` kind, and monthly review? | Retire all three |
| D6 | A 30-day freeze after landing: removals only | Yes |
| D7 | Keep the Gmail connector? Publish this record in the public repo? | Geoff's call on both |

Geoff accepted D1 to D6 as recommended on 2026-11-10. On D7 he dropped the Gmail connector. He
ruled later that day that the record stays local for now, so the branch is not pushed.

## Measuring the result

Thirty days after pass 3 merges, the scripts in `research/tools/` run again, and the baseline table
gains a second column. A goal that missed gets one further change or is withdrawn with its reason.
