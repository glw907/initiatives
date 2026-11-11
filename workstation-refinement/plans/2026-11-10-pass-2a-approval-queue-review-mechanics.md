# Pass 2a plan review: mechanics and feasibility

Target: `plans/2026-11-10-pass-2a-approval-queue-plan.md` at 3b528b5, checked against approval-queue main at 4862322. Line numbers are plan lines unless a file is named.

**Verdict:** the plan cannot be approved as written. Two tasks leave the gate red at their own commit (T4, and Pair B through T6). Pair B builds against an on-disk item layout that no section defines. Four acceptance checks can pass vacuously. Most fixes are small edits to Interfaces and to the file lists.

## Blockers

**1. T4 breaks the gate at its own commit.** Severity: blocker. Tag: correctness. Plan lines 307-321.
- T4 rewrites `lib/packet.ts` to parse the new `facts.json` and `text.md`.
- 25 files outside T4's list import `packet.ts`. They include `lib/keys.ts`, `held.svelte.ts`, `desk.svelte.ts`, `prose.ts`, `server/items.ts`, `server/packet-facts.ts`, `server/packet-decision.ts`, `components/PacketAsks.svelte`, `PacketBrief.svelte`, `PacketRoutine.svelte`, `ItemPanel.svelte`, `routes/+layout.svelte`, `routes/+page.server.ts` and `routes/item/[id=id]/+page.server.ts`.
- The live command still feeds old-grammar packets to that parser (`bin/.local/bin/approval-queue:367`, `node check-brief.ts packet`) until T5 lands.
- `tests/packet.test.sh:358` asserts `approval-brief.md` in the parser's refusal. T4 repoints refusals at the skill, but that file belongs to T5.
- Result: `npm run check` and the shell tests stay red from T4 until T5, T6 and T7 land.
- Fold: T4 adds a new module (for example `lib/facts.ts` and `check-brief.ts facts`) and leaves the old parser alone. The task that moves its last consumer (T7) deletes the old `packet.ts`, `packet.test.ts` and the old seeds. T5 points the command at the new subcommand.

**2. T6 breaks svelte-check on Svelte files it does not own.** Severity: blocker. Tag: correctness. Lines 338-347.
- T6 changes what `item/[id=id]/+page.server.ts`, `+page.server.ts` and `+layout.server.ts` return.
- SvelteKit types `+page.svelte` and `+layout.svelte` from those load functions. Those files belong to T7 and T9.
- Result: the Pair B merge commit is red until T7.
- Fold, one of three:
  - Make T6's load changes additive (keep the old fields until T7 drops them).
  - Give T6 the minimal type edits in the two Svelte files.
  - Run T6 sequentially in front of T7 and drop Pair B (T5 then runs alone, which costs about 25 path minutes).

**3. No section defines the item directory layout, yet three tasks depend on it.** Severity: blocker. Tag: correctness. Lines 134-180, 287-295, 325-347.
- `packet` has no argument for the snapshot directory (line 140), so it cannot know where `heads.json` and the `.patch` files are.
- Nothing names the files `packet` writes into `items/<id>/`: the copied facts and text, the snapshot, the routine data (checks, ordered files, line counts), heads, `merged.json`, `notes.json`, `replies.json` and `revises`. Today's layout is `packet.json`, `packet.md` and `parts/` (live items such as `20261101T090321-3628943`).
- T2 (Pair A) reads "the item's stored parts" before T5 has defined that storage. `tests/merge.test.sh` then pins a layout T5 may change, and that file is not in T5's list.
- T5 and T6 run in parallel, one writing the shape and the other reading it.
- Fold: add an "Item directory" block to Interfaces with every file name and its JSON shape (routine data included). Add a `<snapshot dir>` argument to `packet`, or fix its location beside `facts.json`. State that `merge` reads `items/<id>/heads.json`.

## Major

**4. The throwaway-instance mechanics do not work as written.** Severity: major. Tag: correctness. Lines 215-216, 263-270, 35-36, 53-54.
- **The port is fixed at build time.** `vite.config.ts:8-11` defines `__QUEUE_PORT__`, and `hooks.server.ts:6` rejects any other Host header. So one worktree's `build/` serves only one of 7941, 7943 and 7945.
- **The build goes stale.** The command builds only when `build/index.js` is missing (`approval-queue:831-832`). After T7 and T8, CT would serve T0's old build.
- **`tmp/` is not ignored, despite the plan saying it is.** `git check-ignore -v tmp/x` exits 1. There is no root `.gitignore`, and `.git/info/exclude` covers only `.claude/worktrees/`.
- **Pair worktrees start empty.** An `isolation: "worktree"` checkout lacks the untracked `tmp/` wrappers and stub, and lacks `node_modules`. T3's throwaway check and the T5 and T6 gates cannot run until the subagent runs `npm ci` itself.
- **Playwright is not installed.** It is not a dependency of the app. It exists only in npx caches (1.64.0-alpha and 1.66.0-alpha), and no step says which package version matches `chromium-1248`.
- Fold:
  - Add a pre-flight check that `git check-ignore -q tmp/x` succeeds. If it fails, append `tmp/` to the file named by `git rev-parse --git-path info/exclude`, which every worktree shares.
  - `aq-start <port>` always runs `APPROVAL_QUEUE_PORT=<port> npm run build`, then starts the server.
  - Use one port per worktree.
  - Every pair prompt starts with `npm ci --prefix <abs worktree>/approval-queue` and calls the wrappers by absolute path in the pass worktree.
  - T0 names the exact Playwright install, for example `npm install --prefix <abs>/tmp/pw playwright-core@<x>` with `executablePath` set to the chromium-1248 binary.

**5. The prose anchor has no offsets, but the four re-place steps need them.** Severity: major. Tag: correctness. Lines 169-170 against 372-374.
- Interfaces gives a prose anchor `{section, quote, prefix, suffix}`.
- The docs-kind model T8 must copy stores `from` and `to` (`lib/editor/comments.ts:13-17`). Its `place()` tries the offsets first and falls back to "nearest the old offset" (`comments.ts:56-64`).
- Without offsets, two of the four steps cannot run.
- Fold: add `from` and `to` to the anchor, measured in the section's rendered `textContent` with LF line endings. State which text the offsets index.

**6. T3 deletes the code T8 is told to reuse.** Severity: major. Tag: correctness. Lines 297-305 against 372-375.
- T3 removes `lib/editor/**`, which holds `comments.ts` (`place()` and its tests) and `margin.ts` (`stack` and `WIDE_MARGIN`, used by `Margin.svelte`).
- Fold: T3 moves `comments.ts`, `margin.ts` and their tests to `lib/anchors.ts` and `lib/margin-stack.ts` instead of deleting them. Otherwise T8 cites `git show 4862322:approval-queue/src/lib/editor/comments.ts`.

**7. "Decided for you" has no page section and no decision field.** Severity: major. Tag: correctness. Lines 113-124, 165-170, 349-363.
- The design says the close packet lists "Decided for you" with the same evidence fold, and Geoff may change one (design lines 104-107).
- Interfaces carries `decidedForYou` in the fact file only. The `text.md` grammar has no section for it, T7 does not render it, and the decision schema `calls: [...]` has no way to record a changed entry.
- The prototype has no such section either, so T7's visual reference gives no guidance.
- Fold: add a "Decided for you" block in section 5 (cards with the applied option, collapsed). Add `decidedForYou: [{call, choice, changed}]` to the decision. Add a T7 acceptance line for it.

**8. With no live waiter, nothing marks a packet out of date.** Severity: major. Tag: correctness. Lines 176-180.
- Geoff ruled the failure behavior: "The server marks the packet out of date and refuses an approve" (design lines 264-265 and 311).
- The plan writes `stale.json` only from a live waiter or a running `collect`. T1's #59 fix makes "the waiter is gone but the item stays" the normal reboot case, and then the app accepts an approve on a moved head.
- `--match-head-commit` still blocks a wrong merge, so the anti-goal holds. The ruled page behavior does not.
- Fold: the approve action, and optionally the load, re-reads each pinned head server-side (`gh pr view --json headRefOid`, as `approval-queue:611` does) and returns 409 on a mismatch. `stale.json` remains a waiter-side cache. This is a mechanism choice, not an owner fork.

**9. No tool lists unanswered notes on an approved packet.** Severity: major. Tag: correctness. Lines 182-196.
- The design's anti-goal is "A note you wrote that the session never answers."
- `pending` lists only digest notes. Once an approve is collected and logged, nothing shows notes still waiting for a reply.
- Fold: `pending` also prints `<item id>\tnotes\t<count>\t<title>` for a decided item with notes and no matching reply. T5 tests it.

**10. `PREMERGE_DONE=<n>` conflicts with this plan's own rules and with pass 2b.** Severity: major. Tag: correctness. Lines 148-151, 212-214.
- The plan bans inline environment assignments (line 213).
- Pass 2b's allow rule `Bash(approval-queue merge *)` does not match `PREMERGE_DONE=5 approval-queue merge …`. 2b T2 already flags this as unproven.
- A bare `<n>` is ambiguous when an item holds `a/x#12` and `b/y#12`.
- Fold: replace the variable with a repeatable `--premerge-done <owner/repo#n>` flag. Pass 2b's T1, T4 and "Close and cutover" step 4 then name the flag.

**11. The out-of-date and wait rules have no tests or no usable timing.** Severity: major. Tag: correctness. Lines 287-295, 332-336, 162-163, 176.
- T5's list has no case for the head poll that writes `stale.json`.
- T2's list has no case for `merge` refusing an item that is out of date.
- The fixed 30-second, 15-minute and 60-second intervals make T5's "pending twice then passing" case last at least 60 seconds, which breaks `packet.test.sh`'s `timeout 20` idiom (line 328).
- Fold: add environment overrides used only by tests (for example `APPROVAL_QUEUE_POLL_S` and `APPROVAL_QUEUE_POLL_MAX_S`). Add a T5 case where a moved stub head writes `stale.json`, and a T2 case where `stale.json` present gives exit 2.

**12. Four acceptance checks can pass vacuously.** Severity: major. Tag: correctness.
- **T11 Vale (line 405).** `vale README.md` in this repo prints "0 errors … in 0 files" (probed): no config matches. Fold: name the `--config` path for the developer-docs voice, and require "in 1 file".
- **T4 grep (line 320).** `grep -n REGISTER tests/ scripts/` without `-r` prints "Is a directory" to stderr and nothing to stdout with `/usr/bin/grep` (probed, exit 2). Under the harness's ugrep shim it recurses and fails instead, because `scripts/gate.sh:4` names REGISTER and T4 does not own that file. `tests/claude-approval-queue-reminder.test.sh:56` and `approval-queue:248` also name the register. Fold: `grep -rn -e REGISTER -e approval-brief tests scripts bin` exits 1. Add `scripts/gate.sh` to T4's files, and give the `approval-queue:248` line to T5.
- **T0 references (line 270).** The prototype's views are `#v-packet`, `#v-digest` and `#v-history`, shown by script. Dark mode is `prefers-color-scheme` (prototype line 33). A wording switch sits on top (line 168). Six non-empty PNGs can be six shots of one view. Fold: the render activates each view and the "Fable 5.2, unedited" wording, emulates `colorScheme: 'dark'`, and acceptance requires six distinct hashes.
- **T3 "still renders" (line 305).** Undefined. Fold: `curl -sf http://127.0.0.1:<port>/item/<id>` returns 200 and contains the fixture's headline. Also add `grep -n -e codemirror -e lezer approval-queue/package.json` exits 1.

**13. T1 breaks a test file it does not own.** Severity: major. Tag: correctness. Lines 278-279.
- `tests/packet.test.sh:403` runs `"$SCRIPT" pr …`. T1 retires `pr`, so the gate is red at T1.
- If T1's new lifecycle case waits on an old-grammar `packet`, T5's grammar change breaks `lifecycle.test.sh`, which is not T5's file either.
- Fold: add `tests/packet.test.sh` to T1's files. T1's TERM case uses the kept `design` form as its waiter, as `lifecycle.test.sh` does today.

**14. The visual bar has no matching fixture, and the target-size bar cannot be met.** Severity: major. Tag: correctness. Lines 362-363, 88-90.
- The prototype is the real 9 November stop packet. A grade of "no structural difference" needs a fixture with the same calls, claims and folds. Neither T4 nor T7 names that fixture.
- "Every control's target is at least 24 by 24" fails on inline links in prose and citations. WCAG 2.5.8 exempts inline targets.
- Design and close packets have no reference at all, so #39's tables go ungraded.
- Fold: T4 writes `fixtures/facts-stop.json` and `text-stop.md` from the prototype's content and T7 grades with them. Add the inline exception to the bar. Add a check that a design fixture with a table renders `table` classes.

**15. The monthly decision review leaves an orphan timer on both hosts.** Severity: major. Tag: correctness. Line 302.
- T3 deletes `docs/decision-review/`, which D5 retires.
- `decision-review.timer` is still enabled (next run 2026-12-01 00:39). `~/.dotfiles/bin/.local/bin/decision-review-notify:13` sends Geoff to the deleted `prompt.txt`.
- `~/.dotfiles/bluefin/bootstrap.sh:342` enables the timer on every host. Neither plan retires the timer, the script, `~/.dotfiles/README.md:64` or `SECOND-WORKSTATION.md:318`.
- The approval-queue `README.md:10` and `README.md:58` also cite the folder (T11 can cover those).
- Fold: add a task to pass 2b that disables and removes the timer and notify script and edits the bootstrap and README lines. State what pavilion and thinkpad-x1 each get (`systemctl --user disable --now` at the next pull on each).

**16. Neither plan says how thinkpad-x1 is cut over.** Severity: major. Tag: correctness. Lines 446-453.
- `bootstrap.sh:304-314` clones and installs approval-queue on both hosts.
- The cutover pulls, builds and restarts on one host only. After pass 2b's skill syncs, the other host's old command refuses new-grammar packets, and its own live queue may hold undecided items.
- Fold: add a host line naming pavilion as the cutover host. For thinkpad-x1, the first session there runs the same `pending` check, then pull, `npm ci`, build and `pkill`. Record it in both STATUS files and the initiative record.

**17. Three design gaps must go to Geoff before launch, not at close.** Severity: major. Tag: correctness. Lines 11-16, 31-33, 232-234.
- The design carries no path estimate, no scoped backlog sweep and no pre-flight list.
- The plan supplies the estimate and the sweep and records a design-session miss. But it says "Nothing for Geoff", and it sends the sweep verdicts only in the close packet. Pass-core (Lifecycle step 1) says approving a design approves its backlog edits, so the folded closes have no approval yet.
- Fold: put the 250-minute estimate, the 16-row sweep and the empty pre-flight into pass 2b's pre-launch packet as asks, before 2a launches. The close packet then carries only the outcome.

**18. The clock-stop answer contradicts D2, and no ceiling is named.** Severity: major. Tag: correctness. Lines 419-422.
- "A second stop on the same task goes to Geoff" contradicts D2 as the plan quotes it ("the stop writes a line in the PR and does not block").
- No path or spend ceiling is named. Pass-core says only a ceiling, an untraced cause or a disallowed escalation stops the run.
- Fold: every clock stop writes a line and continues. Name a path ceiling (for example 500 minutes, which is the raw figure) as the one stop.

**19. Browser steps do not say how long to wait.** Severity: major. Tag: correctness. Lines 91-101.
- Today's app holds an approve for 5 seconds before posting (`ItemPanel.svelte:11` and `:1130`), and #38 contemplates keeping that hold.
- Notes save "on each pause in typing".
- CT steps 3, 4, 6 and 7 name no wait, so a reload or a `decision.json` read can race the save and fail without cause.
- Fold: T7 records whether the Undo hold stays. Each CT step polls for its file (`notes.json` or `decision.json`) for up to 15 seconds. The approve action writes the notes it was posted, so a note typed just before Ctrl+Enter cannot be lost (see 23).

## Minor

**20. The estimate arithmetic does not add up.** Tag: optional. Lines 11, 414-415.
- The task figures sum to 300 with pairs counted twice, not 318.
- 485 × 0.5 is 242.5, not 250.
- The ratio itself is reasonable: 0.5 sits above the p90 of 0.4, and the clock stop fires only past about 2.5 times the p90 actual.
- T0 at 8 minutes stops at 16, which is low given the Playwright setup in finding 4 and the stub writing. Raise it to about 15.
- CT at 25 minutes holds two Playwright runs, one Fable call, five visual-verifier grades and Orca. Raise it to about 35, or reuse the T7 and T9 grades (finding 21).

**21. Over-ceremony costs about 20 to 30 path minutes.** Tag: optional. Lines 295, 336, 88-90.
- "Each case fails when its rule is removed" means about 14 mutate-and-rerun cycles on new code. The test-first red run already proves each case, so this costs roughly 15-25 path minutes and is likely to trip T2 or T5's clock.
- CT step 2 grades the same views T7 and T9 already graded.
- Fold: record each case's test-first red run instead of the mutations. CT reuses the T7 and T9 verdicts when no UI file changed after them.

**22. A `merge` rerun stops on a PR that is already merged.** Tag: correctness. Lines 151-153. If a merge succeeds and the command dies before writing `merged.json`, or a PR was merged outside the command, the rerun calls `gh pr merge` again and stops with exit 1. Fold: check `gh pr view --json state,headRefOid` first, and treat MERGED at the pinned head as already merged.

**23. Interfaces leaves smaller holes.** Tag: correctness.
- `calls[].call` is undefined (index or question text). Line 166.
- `merge` on a design packet, which has no PRs, has no stated exit.
- Finding a revision "by PR refs" does not work for a design packet; use `design.{repo,path}`.
- A `pending` digest line (`<note id>\tdigest…`) collides with the item-id first column consumers run `collect` on, and `reply <id>` does not say which id a digest note takes.
- It is unstated whether `--check` waits on pending checks; it should not.
- The fact file's `initiative` key duplicates the positional `<initiative>` argument.
- It is unstated whether approve takes its notes from the post or from `notes.json`.
- Fold: one sentence each in Interfaces.

**24. The #61 fallback should key on the exact gh error.** Tag: correctness. Line 136.
- The gh source returns "the diff contains terminal escape sequences; pass --allow-escape-sequences to output it anyway" when stdout is not a TTY (cli/cli `pkg/cmd/pr/diff/diff.go`).
- The gh manual says escape sequences are "neutralized" by default, which describes a terminal; the backlog's "refuses" is correct for a pipe.
- Fold: retry on that string, have the stub emit it, and quote it in the plan.

**25. CT could touch live state.** Tag: correctness. Lines 95-97, 215, 443.
- The live queue runs as `node …/Projects/approval-queue/approval-queue/build` (pid 345586). An `aq-stop` written as `pkill -f approval-queue/build` would kill Geoff's queue.
- If the stub leaks off PATH, `approval-queue merge` calls the real `gh`.
- Close says the executor "never runs `approval-queue`", which contradicts CT.
- Fold: `aq-stop` kills by the pid file it wrote. Fixtures use a nonexistent owner (for example `aq-fixture/sample#1`). Each wrapper asserts that `command -v gh` resolves to the stub. Reword Close to "never runs the installed `approval-queue`".

**26. The Before-merge section needs tightening.** Tag: correctness. Lines 446-453.
- `ls items/*/item.json` cannot show decided status. Use: for each `item.json`, `decision.json` exists.
- Step 2 runs after the merge. Under today's guard, 2a's PR carries `## Before merge`, so pass 2b's cutover step 2 needs `PREMERGE_DONE=<n>`, which it omits.

**27. Running the gate.** Tag: correctness.
- The prompt never says to run the full gate before each task commit. T8 to T11 have no gate line, and there is no CI. Add it to the prompt, and have each task report name the gate verdict.
- The gate has no Vale leg, so Vale must rerun after the last README edit in Close.

**28. "A `cd <dir>` alone, then each command alone" does not work in a subagent.** Tag: optional. Lines 212-217. A subagent's working directory resets between Bash calls. Say instead that subagents use absolute paths and their isolated worktree as the default directory.

**29. File-list slips.** Tag: correctness.
- T4 says both `fixtures/facts-*.json` and `approval-queue/src/lib/fixtures/**` (lines 312 and 316).
- T9's rail lives in `+layout.svelte`, which is T7's file.
- No task names the client call that appends to the fold log (T7).
- #41 has no test in T1.
- #43's read-to-write 410 case is missing from T6's test-first list.

**30. Live commands are not written out in full.** Tag: optional. The Orca start (debug file, speech off, the Chromium accessibility flag), the Playwright invocations and the wrapper commands are not spelled out where they run. The pre-flight has no cheap-case answers: a busy port means take the next free odd port, and a running Orca means ask the conductor.

**31. No standing answer if Fable is unavailable in CT step 1.** Tag: optional. Add: record it and run step 1 at the next point Fable is available, without blocking the pass. Also reconcile "fails if any step does not hold" with step 1's record-and-go wording.

## Pair check (question 2)

- **Pair A:** file-disjoint (`bin` and `tests/merge.test.sh` against `src/**`, the package files and `docs/decision-review`). It still depends on finding 3 through stored heads.
- **Pair B:** file-disjoint, but semantically coupled through the undefined item directory (finding 3), and its merge commit is red (finding 2).
- **Pair C:** disjoint. T10 needs no `npm ci`.

## Checklist items with no finding

- The risk class (`runner`) and the per-task classes fit the change.
- The seven ask rules exist (`lib/packet.ts:95`).
- The `gh pr merge` flags are confirmed from the gh manual: `--match-head-commit`, `--merge` and `-R`.
- `gh pr checks` reports pending as exit 8 and as `bucket` `pending`.
- The named skills load through the Skill tool, with no `disable-model-invocation`.
- The #60 verdict (duplicate of #59) matches the live item directories, which have no `item.json` and no `decision.json`.

## Probes run

- `git check-ignore -v tmp/x` exits 1.
- `/usr/bin/grep -n X dir/` prints nothing to stdout and exits 2.
- `vale README.md` reports 0 files.
- `HOME=<empty dir>` still resolves node and npm.
- The merge guard hook blocks even `gh pr merge --help` in this session, so I confirmed the merge flags from the gh manual instead.

Files cited:
- /var/home/glw907/Projects/approval-queue/bin/.local/bin/approval-queue
- /var/home/glw907/Projects/approval-queue/approval-queue/vite.config.ts
- /var/home/glw907/Projects/approval-queue/approval-queue/src/hooks.server.ts
- /var/home/glw907/Projects/approval-queue/approval-queue/src/lib/editor/comments.ts
- /var/home/glw907/Projects/approval-queue/tests/packet.test.sh
- /var/home/glw907/Projects/approval-queue/scripts/gate.sh
- /var/home/glw907/.dotfiles/bin/.local/bin/decision-review-notify
- /var/home/glw907/.dotfiles/bluefin/bootstrap.sh
