# Workstation backlog triage, 2026-11-28

The workstation backlog (`~/.dotfiles/BACKLOG.md`) held 68 open items, and 29 of them had no sweep stamp from
the last 90 days. The sweep skill calls a full sweep due past 15. A fresh reader on Opus read each of the 29
against the code at commit `5ff47d58` and proposed a verdict. Nothing in the backlog has been edited.

The reader proposes to keep 11 items as they are, reword 8, close 2 as already done, and drop 8. Seven of the
eight drops ask for fixes to tools that the move to `building-from-specs` deleted between 2026-11-21 and
2026-11-22.

Geoff's approval of this list lands it in one commit. Kept and reworded items gain a sweep stamp, the two done
items move to `## Done`, and each drop moves to a new `## Won't do` section with its reason.

## The 29 items, oldest first

| Item | What the reader found at the commit | Verdict |
| --- | --- | --- |
| #68, close the Low findings from the first refinement review | `cairn-run-gate` lines 257 to 266 still accept any live parent process as its marker. The item's other two points repeat #103. | reword |
| #71, bring back the Svelte language server | `mise/.config/mise/config.toml` still has no Svelte entry. The reader could not check whether a newer release fixes the cause. | keep |
| #82, let `claude-launch-guard` tell a plan from other files | `claude-launch-guard` was deleted in `fad437a8`. | drop |
| #83, build one index of Geoff's rulings for the advisor | The advisor's rules were deleted with `pass-core` in `fd123218`. | drop |
| #86, give a `## Before merge` step a place in a merge document | The approval queue and its merge document are retired. Merges run one pull request at a time. | drop |
| #87, drop `--premerge-done` from the Survey release steps | `survey/releasing.md` lines 28 to 31 no longer use it. Fixed by `e66d92af`. | done |
| #88, limit Node's compile cache in `/tmp` | Nothing in the repo sets a limit or prunes the cache. | keep |
| #89, let a worktree session run compound commands that touch no git | Claude Code's worktree guard refused a plain `git -C` pipeline during this sweep. | keep |
| #90, make a command's rewrite list the old command's side effects | The rule is still missing. Its home was `pass-core`, which is gone, so it now belongs in `writing-a-spec.md`. | reword |
| #92, drop the allow rule for `claude-mail.sh` | `settings.json` has no such rule. Removed in `8a24900a`. | done |
| #93, move the due full sweep out of the design, in the sweep skill | The workstation half went with `pass-core`. The skill in `glw907/standards` still says the full sweep runs beside a design's. | reword |
| #95, restart a background session that stops on an API error | A chain now notices the stopped task (`chains.md` lines 33 to 35) and leaves the restart to Geoff. Nothing resumes it. | reword |
| #96, keep `/goal` out of launch prompts and catch refused launches | `/goal` is now the launch form on purpose. No check of the goal's length exists before launch. | reword |
| #97, settle which of two rules opens the desk's brief | The desk's rules were deleted in `fd123218`. | drop |
| #98, say where the desk gets each round's `round-watch` prefix | Both the desk's rules and `round-watch` were deleted. | drop |
| #100, fix three loose pointers in the conductor's rules | Every file with those pointers was deleted in `fd123218`. | drop |
| #101, stop `claude-git-guard` refusing a tags-only forced push and dry runs | Both false refusals still hold, at lines 381 to 422. | keep |
| #102, cover the staging and merge spellings `claude-git-guard` misses | The misses hold. The item's note that a spec will replace the merge half is out of date. | reword |
| #103, cover the test commands `claude-tail-guard` misses | Every fault the item names is still in the code. | keep |
| #104, cover the `.env` commits `claude-secret-guard` misses | The routes the item names still get past the guard. | keep |
| #105, cover the wrappers `claude-block-pass` misses | The listed wrappers still let `pass-cli` through. | keep |
| #106, close the spellings that get past eight deny rules | All eight gaps are still in `settings.json`. | keep |
| #107, act on the auto-mode critique of the custom entries | Two of the five points are settled. Three stand, and the entries changed after the critique ran. | reword |
| #109, trim thinkpad-x1's Chromium | `browsers.md` and `docs/STATUS.md` still list the laptop's steps as open. | keep |
| #110, record engine-consult's first-run note in the cairn rulings ledger | The note was a one-off instruction that deleted itself, and the ledger holds only rulings. | drop |
| #111, carry the front-door "one section per read" rule into `cairn-writing-docs` | That skill now covers only `docs/editors/` and `docs/admin/`. | drop |
| #112, find why one `cleanroom` test fails some gate runs | The cause is visible: `record_state` writes the ledger row before `state.json`, and the test waits only on the ledger. The fix is what is left. | reword |
| #120, make the session count match how a task session runs | `SKILL.md` line 33 still counts child sessions. | keep |
| #127, make small desktop config changes land directly | Still an idea, with no skill written. | keep |

## The eight drops

Each row gives the best reason to keep the item and the reader's answer to it.

| Item | The case for keeping it | The answer |
| --- | --- | --- |
| #82 | A prompt could still name a plan in an unexpected place. | The guard is gone. A task now launches from the `/goal` line, which reads no plan file. |
| #83 | Background sessions still make judgment calls without the ruling in front of them. | The spec process puts each ruling into the approved spec before the build, so the spec is the index. |
| #86 | A step may still have to run between two merges. | No document merges several pull requests any more. |
| #97 | A long brief could still bury a settled problem. | The desk and its rounds are deleted, and reports follow `building-from-specs`. |
| #98 | A finished task that nobody announces is a real failure. | The chain tick and the watcher now catch a finished task. |
| #100 | Loose pointers mislead a reader. | The files that held them are deleted. |
| #110 | Nobody records what the first live consultation taught. | The ledger's header limits it to rulings. A lesson belongs in the consultation's record. |
| #111 | No skill tells a session to draft the cairn front door one section at a time. | The workstation has no home for the rule. If the front door needs it, the item belongs in the cairn-cms backlog. |

## The eight rewords

Each row is the item's proposed new text.

| Item | New text |
| --- | --- |
| #68 | `cairn-run-gate` takes any live ancestor as the `CAIRN_RUN_GATE_ACTIVE` marker (`bin/.local/bin/cairn-run-gate` lines 257 to 266), so a top-level `CAIRN_RUN_GATE_ACTIVE=$$ cairn-run-gate` skips the lane lock. Also require that `/proc/<pid>/cmdline` names `cairn-run-gate`. Item #103 tracks the `claude-tail-guard` points. |
| #90 | A spec task that replaces a command or script lists every side effect of the old one (processes started, files written, windows opened, network calls) and marks each kept or retired. Add the rule to `references/writing-a-spec.md` through `claude-infra`, as a spec-writing test case first, per #115. |
| #93 | In `glw907/standards`, the sweep skill's "The two sweeps" says a full sweep runs beside a design's scoped sweep. Reword it so a due full sweep runs as a separate session and document, in the words of the spec-based process. |
| #95 | A chain tick stops a branch whose task reads `blocked`, `failed`, or `stopped`, and relaunching is Geoff's call. Decide whether a tick resumes, once, a task session whose transcript ends in an API error. |
| #96 | A task's `/goal` condition is capped at 4,000 characters, and a goal over the cap opens a session that does no work. Have "Launching a task" check the condition's length before launch, and have the tick and the watcher treat a setup `needs` value as a refused launch. |
| #102 | The guard misses `git commit -m wip .`, pathspec excludes, the `nice` wrapper, `sudo -u <user>`, `xargs -I {} gh pr merge`, and `gh pr --repo o/r merge`. A fake heredoc start hides every later line from it. The merge checks now apply only in a task session. |
| #107 | Rerun `claude auto-mode critique --model opus` on the current entries first. Still open from the 2026-11-20 run: the merge entry names two rules and leaves "approved that specific change" undefined, the sweep and DNS entries rest on conditions the classifier never sees, the DNS entry doesn't clear the default DNS rule, and the sweep entry names "Irreversible Destruction", which is no rule's name. |
| #112 | `test_a_run_past_cap_min_ends_as_stopped_time` fails now and then because `record_state` in `bin/.local/bin/cleanroom` lines 762 to 775 writes the final ledger row before `state.json`. Write `state.json` first, or have the test wait for both. |

## What was checked twice

The planning session confirmed at `5ff47d58` that `claude-launch-guard`, `round-watch`, and the `pass-core`
references for the advisor, the desk, the conductor, and `ready.md` are all missing. It also confirmed that
`premerge-done` has no hit under the Survey skill and `claude-mail.sh` has none in `settings.json`. The other
rows rest on the reader's report alone.

The reader read three targets in live checkouts, with no pinned commit: the sweep skill in `glw907/standards`
for #93, and cairn-cms for #110 and #111. It read the code for #102 and #103 and ran neither guard, so the
line-continuation case in #102 and the comment-line fault in #103 stay as filed.
