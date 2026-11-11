Reviewer: standards:plan-reviewer (mechanics lens), 2026-11-10, against the uncommitted plan at c253f4d.

# Mechanics review: Pass 1 workstation plan

**Verdict: needs folds before launch.** Two blockers. The first turns `main`'s gate red after the merge and gets past the pass's own gate. The second breaks every rewritten gate call.

**Target:** `/var/home/glw907/Projects/initiatives/.claude/worktrees/workstation-refinement-pass-1/workstation-refinement/plans/2026-11-10-pass-1-workstation-plan.md` (uncommitted). The repo is `~/.dotfiles` at `c253f4d`.

**Checked:**
- Line and file claims, against the source.
- The hooks docs (`code.claude.com/docs/en/hooks.md`) and the permissions docs (`permissions.md`).
- `claude auto-mode defaults`, `claude plugin list --json` and `claude agents --json`.
- A scratch probe of `stow -R`, and `strings` on golangci-lint.

**Confirmed accurate:**
- The 22 dead and 8 redundant rules exist as listed.
- Environment indices 2, 5 and 6 match the defaults word for word.
- `registry.md:561`, `unattended-work-guards.md:20`, `bootstrap.sh:470-473` and `SECOND-WORKSTATION.md:353,376-378` are correct.
- `apply_settings` writes `{**live, **tracked}` (`claude-tooling-sync:130`).
- The lock message `parallel golangci-lint is running` is in golangci-lint 2.15.0.
- The live file holds `model` and `modelSettings` as described.
- `stow -R` removes a dangling link (scratch probe).
- The Geoff deny-rule `sed` patterns match exactly two lines (`settings.json:193,196`).

## Blockers

### 1. T1's nested-call marker leaks into the gate's own test suite and breaks `main` after the merge (blocker, correctness)
- **Where:** plan:146-149 and 161-167. `scripts/check.sh:77` runs `tests/cairn-run-gate.test.sh` inside the gate.
- **Defect:**
  - Once T1 is live, the detached run exports `CAIRN_RUN_GATE_ACTIVE=1` into the gate's environment.
  - Every `"$SCRIPT"` call in the test file inherits it and takes the foreground nested path. Every existing case that expects `gate started`, exit 75, vanish handling or receipts then fails.
  - The test file unsets only `CAIRN_GATE_LANE` (`tests/cairn-run-gate.test.sh:24`).
- **Why the pass doesn't catch it:** `scripts/gate.sh:11` calls the live, stowed `cairn-run-gate` from PATH. That is the main checkout's old copy, which exports nothing. So the pass's gate stays green, and the red first appears on `main`'s next gate.
- **Fold:**
  - Add `unset CAIRN_RUN_GATE_ACTIVE` beside `unset CAIRN_GATE_LANE`.
  - Case (1) sets the marker per call.
  - Add one acceptance proof: `CAIRN_RUN_GATE_ACTIVE=1 bash tests/cairn-run-gate.test.sh` passes.

### 2. T2's `updatedInput` would drop the call's other fields, and rebuilding from tokens corrupts the command (blocker, correctness)
- **Where:** plan:175-182. `claude-tail-guard:61-68`.
- **What the docs say** (hooks.md, PreToolUse table): `updatedInput` "Replaces the entire input object, so include unchanged fields alongside modified ones. Claude Code evaluates permission rules and a Bash command's auto-background eligibility against the input your hook returns."
- **Defect 1, dropped fields:** the plan sets `updatedInput` to "the command minus those stages", and the test checks only `updatedInput.command`. A bare `{"command": ...}` drops `timeout: 600000`, `description` and `run_in_background`. The gate call then runs under the default timeout, against `cairn-run-gate`'s 540-second wait.
- **Defect 2, corrupted commands:** the guard's `shlex` tokenizer strips quotes and splits `2>&1` into `2>`, `&`, `1`. Rebuilding with `shlex.join` produces `cairn-run-gate 'npm run check' '2>' '&' 1` for the plan's own example (`cmd 2>&1 | head -40`), and it turns `"$X"` into `'$X'`.
- **Fold:**
  - Return `{**tool_input, "command": stripped}`.
  - Compute `stripped` by slicing the raw string: an end-anchored strip of `\s*\|&?\s*(tail|head)(\s+-?[\w]+)*` stages. Anything else takes the deny path.
  - Add tests that assert `timeout` survives, that `2>&1` and a double-quoted `"$X"` survive byte for byte, and that the output carries `hookEventName: "PreToolUse"`.

## Major

### 3. Three after-merge steps are writes auto mode may refuse, and none was probed (major, correctness)
- **Where:** plan:384-389. The plan's own probes (plan:57-67) covered only the tracked file in a worktree, `mcp add -s local` and `apply`.
- **Steps at risk:**
  - Step 2 edits the live `~/.claude/settings.json` with `python3`. That is a write to Claude's own settings, the [Self-Modification] class the probe already saw refused.
  - Step 3, `claude plugin uninstall`.
  - Step 4, `claude mcp remove -s user`.
- **Why it matters:** the standing answer (STATUS plus `notify-send`) turns each refusal into a mid-run wait on Geoff, which is a planning miss under pass-core "Pre-flight and owner-only steps".
- **Fold (recommended):** chain steps 2 and 3 into Geoff's existing plain-terminal after-merge command:
  - `jq 'del(.skipDangerousModePermissionPrompt)'` over the live file, through a temporary file and `mv`.
  - Then `claude plugin uninstall -s user <id>` for each of the four.
- **Alternative:** probe both in one `claude --bg` session now, and restore afterwards.
- Write each command out in full. Step 3 names no plugin ids or scope today.

### 4. Owner decision: poplar keeps the four plugins at project scope, so step 3's check can't pass (major, correctness, OWNER FORK)
- **Where:** plan:386 and plan:282-285. `~/Projects/poplar/.claude/settings.json:5-13` is tracked, and `claude plugin list --json` shows `code-review`, `code-simplifier`, `skill-creator` and `superpowers` at project scope for poplar (`superpowers` is set `true` there).
- **Defect:** step 3 uninstalls at user scope by default, so "`claude plugin list` lists none" fails. Poplar sessions also still load these plugins, including superpowers.
- **Options:**
  - (a) Narrow the check to user-scope rows and file a poplar backlog item. This follows the design rule "A repo-side item rides that repo's next product pass".
  - (b) Widen the pass to edit poplar.
- **Recommendation:** (a).

### 5. The clock-stop answer contradicts Geoff's ruling D2 (major, correctness)
- **Where:** plan:413-414. Design:271 and design:278 ("Geoff accepted D1 to D6").
- **Defect:** D2 rules that the twice-the-estimate stop no longer blocks; it writes a line in the PR. The plan still has the executor wait and the conductor ask, which costs an attended event Geoff has already ruled out. Pass-core step 1 says a standing approval like this is applied "in place of stopping".
- **Fold:** "Clock stop: write one line in the PR's `## Decisions` (D2) and go on. The 350-minute path line is the only ceiling."

### 6. T5's reviewer verdict has no answer for the cheap case (major, correctness)
- **Where:** plan:229-230 ("a `fix` or `escalate` verdict stops the line").
- **Fold:** on `fix`, apply the findings verbatim, rerun the reviewer once, and go on. Only `escalate`, or a `fix` that comes back after its fix, stops.

### 7. The launch hold guards the wrong moment (major, correctness)
- **Where:** plan:31-35 and 410.
- **Defect:**
  - The hazard it names is a merge going live on the main checkout. The launch only works in an isolated worktree, and the merge waits on Geoff's packet hours later. So the hold delays the launch, possibly by the length of `cairn-cms-setup-tooling-3b`'s whole polish loop, with no ceiling, and checks nothing at merge time.
  - The session list is arbitrary: `cairn-cms-f6` and `approval-queue-pass-2-plan` were also busy, and both use the gate and the settings.
  - Some `claude agents --json` rows have no `status` field, only `state` (seen live).
- **Fold:** drop it as a launch hold. Make it a check before the merge and pull: no session other than the conductor is busy in a repo that uses `cairn-run-gate`. Read the field with `.get('status')`, wait on idle notices, and set a ceiling.

### 8. The design's disk removal was dropped silently (major, correctness)
- **Where:** plan:364-369. The design's "Disk" section says: "Geoff reads the list, and the removal skips any worktree that is dirty or has a live process."
- **Defect:** the plan produces only the dry run. Nothing puts the list in the packet, and nothing removes anything.
- **Fold:**
  - The packet carries the list as an ask.
  - On approval, the conductor runs `git -C <repo> worktree remove <path>` for each row that is merged, clean and has no live process, rechecking `git status --porcelain` and `pgrep` at removal time. Write the command out in full.
  - Otherwise, record the move to Pass 3 as a decision.

### 9. No rerun rule for the shared golangci-lint lock during the pass (major, correctness)
- **Where:** the "Tasks" preamble, plan:130-134.
- **Defect:**
  - Every task's gate runs `tellgrader go check`, which calls golangci-lint. Its lock is per user and shared with cairn-cms's `make -C tool check`.
  - T1's no-replay fix is not live during the pass, because `gate.sh:11` uses the copy on PATH.
  - Until T1 is merged into the session branch, `gate.sh` forwards no `--fresh`.
  - A contention failure therefore replays itself, and the lens item for state outside the worktree is unmet.
- **Fold:** a standing answer for a log line `parallel golangci-lint is running`:
  - Before T1 lands, the session runs `CAIRN_GATE_LANE=light cairn-run-gate --fresh 'bash scripts/check.sh'`.
  - After T1 lands, it runs `bash scripts/gate.sh --fresh`.
  - A pair subagent hands the rerun back to the session, since its guard refuses the wrapped string (`gate.sh:3-5`).
  - Each rerun of that cause doesn't count as a red.

### 10. T6 item 4's cairn-cms rules aren't listed, and exact quoted-string matching is unprobed (major, correctness)
- **Where:** plan:259-267.
- **Defect 1:** "one rule per fixed leg string `gate-tier.mjs` can print" names no strings. `gate-tier.mjs` builds its default output from subsets and file lists (`gate-tier.mjs:83-162`), so only the `--pin` tiers and `TOOL_GATE` are fixed. The "lane prefix the cairn-pass adapter lifts" cites no `file:line`. (The adapter is `cairn-running-passes`, and `pass-gate-tiers.md:173` is the only light-lane mention.) T6's acceptance, "each new rule present", can't be checked against a set nobody wrote down.
- **Defect 2:** the probe proved a prefixed rule with an unquoted trailing `*`. No probe shows that `Bash(CAIRN_GATE_LANE=light cairn-run-gate 'npm run check')`, with its single quotes, matches. The permissions page says nothing on quoting.
- **Fold:**
  - Enumerate the exact strings in the plan, or cut the clause to the two named cairn-cms rules.
  - Add one `claude -p --permission-mode dontAsk` probe of a quoted exact rule before launch, with its result in the probe table.

### 11. Any caller can set the nested-call marker (major, correctness)
- **Where:** plan:146-149. The lock and the memory scope live at `cairn-run-gate:297-339`.
- **Defect:** nothing stops a top-level call from prefixing `CAIRN_RUN_GATE_ACTIVE=1`. That skips the lane lock and the `systemd-run` memory ceiling, which is the 2026-09-14 out-of-memory desktop loss. A session stuck in a long lock wait can find this.
- **Fold:** set the marker to the parent run's pid. The nested path is taken only while that pid is alive and is an ancestor of `$$` (walk `/proc/*/stat` PPid). Add a test where a spoofed marker with a dead pid still queues.

### 12. The after-merge pull can block itself, and Geoff's step can race it (major, correctness)
- **Where:** plan:382 and plan:51-55. Pass-core:342-345.
- **Defect 1:** pass-core lets a session pull only when the checkout "has no live session (`claude agents --json`)". `conductor-dotfiles` itself, and possibly the planner `dotfiles-refinement-1-plan`, have their working directory at `~/.dotfiles` (seen live). Read strictly, the conductor reports the checkout stale and skips the whole after-merge chain.
- **Defect 2:** Geoff's `[you]` step says only "After the merge" and doesn't run `git pull` first. If he runs it before the conductor pulls, his push is rejected after his local commit, and the conductor's `pull --ff-only` then fails.
- **Fold:**
  - The rule ignores the conductor's own row. Any other session there means waiting on its idle notice.
  - Geoff's step runs "after the conductor reports the after-merge steps done" and starts with `git pull --ff-only &&`.

### 13. Owner decision: the estimate and the backlog sweep were made at the plan stage and stated as settled (major, correctness, OWNER FORK)
- **Where:** plan:16-20 and 419-438. Planner prompt line 17 says the design carried neither.
- **Defect:** the lens requires that the gap be recorded as a design-stage planning miss and sent as asks. The plan records no miss, and it moves #3, #40 and #65 to Done and overrules #9 and #27 as settled facts.
- **Options:**
  - (a) Send a pre-launch ask packet, as the lens says.
  - (b) Follow the planner prompt: launch now, put the estimate and the sweep verdicts in the close packet as proposals, and record the design-stage miss under `## Planning misses`.
- **Recommendation:** (b). Every backlog edit lands only through the merge Geoff approves, and the estimate only sets a stop that D2 is retiring.

### 14. Deleting `test_ratchet.py` also deletes the pre-commit hook's secret-scan tests (major, correctness)
- **Where:** plan:325-336. `tests/test_ratchet.py:310-356`.
- **Defect:** `test_h1_staged_secret_with_clean_baseline_fails` and `test_h3_gitleaks_absent_fails_closed` are the only tests that the hook blocks a staged secret and fails closed without gitleaks. The repo is public.
- **Fold:** move their fast-path cases to `tests/test_pre_commit.py`, and add that file to T8's list.

## Minor

### 15. The close step runs its gate too early, and sets no severity floor (minor, correctness)
- **Where:** plan:358-371.
- **Defect:** the gate runs at item 1, before the review's fix chain (item 2) and the `BACKLOG.md` edit (item 4). Nothing says whether a delta review follows the fix chain.
- **Fold:**
  - Order it as: review, then the fix chain and backlog edits, then the gate, `gitleaks git` and `verify` on the final head.
  - After the whole-branch review, there is no delta review. The fix chain is checked by the session's own diff read and the gate, and Low findings are filed.
  - Note that `verify` reads `~/.dotfiles` and the live file (`claude-tooling-sync:87-88`), so before the merge it shows machine state, not the branch.

### 16. The sign-in standing answer has no messenger (minor, correctness)
- **Where:** plan:39-40 and 411-412.
- **Defect:** once the sign-in ends, neither the conductor nor the executor can take a turn, so nobody can tell Geoff.
- **Fold (recommended):** one `[you]` `claude auth login` before launch, which removes the stop. Otherwise, the answer should say Geoff finds it through `claude agents`.

### 17. Nobody is named to finish the laptop, and its drift has no standing answer (minor, correctness)
- **Where:** plan:399-401.
- **Defect:**
  - Who runs after-merge steps 2 to 6 on thinkpad-x1, and when, is unstated.
  - Its daily `check-drift` will flag the Fastmail flatpak and the user-scope `daisyui-blueprint` until then (`claude-tooling-sync:227-229`).
  - The Cloudflare plugin sign-in is per host, so the laptop loses Cloudflare MCP once the connector is removed account-wide.
- **Fold:** the `SECOND-WORKSTATION.md` entry lists the plugin sign-in too. The plan states that those drift lines are expected until Geoff's next laptop session runs the entry.

### 18. The connector steps are in the wrong order (minor, optional)
- **Where:** plan:45-50.
- **Fold:** sign in to `plugin:cloudflare:cloudflare` before removing the deprecated connector, so Cloudflare access has no gap.

### 19. Existing tests that the changes flip, and fixture state the proofs need (minor, correctness)
- **T3:** `posthook_test.go:147-161` (`TestRunWarnsOnChangedLineOnly`) is a warning-only fixture that expects output. It must be rewritten with a finding beside the warnings.
- **T4:**
  - `tests/gather-dotfiles-initiatives.test.sh:44,50,100` assert the removed block.
  - The clock-stop case must point `XDG_STATE_HOME` at a fixture directory.
- **T1:** case (1) needs `CAIRN_GATE_WAIT=5`, or its failing run on `c253f4d` waits 540 seconds.
- **Fold:** name these in each task's acceptance.

### 20. T7's dead-reference claim is vacuous (minor, correctness)
- **Where:** plan:320.
- **Defect:** the check never inspects repo-relative spans like `bin/.local/bin/claude-wf-guard` (`check-claude-refs.py:23-25`).
- **Fold:** drop the claim. The `rg` line is the real check, and it does fail on `c253f4d`.

### 21. T8's Fastmail check isn't mechanical (minor, correctness)
- **Where:** plan:353, "finds only history".
- **Fold:** name the allowed survivors: `SECOND-WORKSTATION.md:87` and `Brewfile:35`.

### 22. The launch guard will pass this launch without checking anything (minor, optional)
- **Where:** plan:14-15. `claude-launch-guard:104,123-126` finds a plan only through a `docs/plans/` path or a prompt-file sibling.
- **Defect:** this plan is in `workstation-refinement/plans/`, and the prompt names `...-executor-prompt.txt` and `...-plan-conductor-prompt.txt` have no `.md` siblings. The guard lets the launch through as "no plan", so the `Permissions checked:` line is never read.
- **Fold:** name the executor prompt `2026-11-10-pass-1-workstation-plan-prompt.txt`.

### 23. The cited prompt files don't exist yet, and the plan is uncommitted (minor, correctness)
- **Where:** plan:14-15 and 69-70.
- **Defect:** the executor prompt, the conductor prompt and the review file the plan cites aren't on disk. Their lens items couldn't be reviewed: push target, conductor name, packet contents.
- **Fold:** commit the plan and both prompts on the local branch before launch, so neither session reads an uncommitted file.

### 24. STATUS is already over its cap (minor, correctness)
- **Where:** plan:138-140.
- **Defect:** `docs/STATUS.md` is 61 lines today, so T0 must trim it, not just "stay at 60".

### 25. The `theme-garden-passes` entry belongs to another initiative's close (minor, optional)
- **Where:** plan:268-272.
- **Defect:** the entry's text says theme-garden's G2 close removes it, through `add-theme-garden-grant.py --remove`, which expects both lines.
- **Fold:** record the early removal in `## Decisions` and in theme-garden's STATUS.

### 26. The class header understates the pass (minor, correctness)
- **Where:** plan:9.
- **Defect:** the pass's highest class is `auth-data` (T5), and pass-core's merge and close rules key on the highest class.
- **Fold:** "Class: `auth-data` (T5 only); every other task `runner`."

### 27. The exact-rule rationale doesn't cover `gate.sh` (minor, optional)
- **Where:** plan:443-444.
- **Defect:** `Bash(bash scripts/gate.sh)` leaves the same residual the decision rejects. A session can edit `gate.sh`, or a `package.json` script, and then run it with no classifier review.
- **Fold:** state that residual in `## Decisions` so the packet reader sees it.

### 28. The probes didn't cover subagent edits (minor, optional)
- **Where:** plan:57-67.
- **Defect:** T7's edits to `CLAUDE.md` and `pass-core` run in a worktree-isolated pair subagent. The probes were main-loop `--bg` sessions.
- **Fold:** state that `autoMode.allow` entries 1 and 2 cover agent worktrees, or move T7 to the session.

### 29. Disk dry-run mechanics (minor, optional)
- **Where:** plan:364-369.
- **Defect:**
  - `du -sh` over about 159 GB can exceed one Bash call. Run it in the background or in batches.
  - `pgrep -f <path>` also matches sibling names (`agent-first-2` matches `agent-first-2b`). The error only marks a worktree live, so it fails safe; anchor with a trailing `/`.

## Over-ceremony

### 30. Two Opus security reads where D4 asks for one (minor, optional)
- **Where:** plan:12 and 229-230, against plan:362.
- **Defect:** T5's blocking per-task Opus read, then a second security read at close, for a message string, one file deletion and one registry line. D4 (design:200-203) puts the `auth-data` security read at close. The blocking read also sits on the path before T6, at about 10 minutes.
- **Fold:** drop the per-task read and keep the close read. Or run it in the background while T6 proceeds.

### 31. Owner decision: Geoff's deny-rule step is a touch with no effect (minor, optional, OWNER FORK)
- **Where:** plan:51-55.
- **Defect:** the plan itself says skipping it "costs nothing".
- **Options:**
  - (a) Drop the step and note the two redundant rules.
  - (b) Keep it, as the design's row lists it.
- **Recommendation:** (a).

### 32. T0 is a single-deliverable task (minor, optional)
- **Where:** plan:136-140.
- **Fold:** fold the 5-minute STATUS edit into T5's session slot.

### 33. T4 item 1 hardens a script Pass 3 retires (minor, optional)
- **Where:** plan:204-206. Design:187 retires `claude-clock-stop`.
- **Note:** it costs nothing on the path, since T3's 20 minutes set pair B. Flagged only.

## Fold record (planner, 2026-11-10)

Each finding was checked against the source before folding. New mechanisms were probed: an exact
quoted allow rule matched in `dontAsk` mode and its compound form was denied, and
`claude-launch-guard` finds a plan outside `docs/plans/` only as the prompt's `.md` sibling
(`PLAN_PATH`, `claude-launch-guard:32`).

| # | Disposition | Where |
|---|---|---|
| 1 | Folded: the test file unsets the marker, cases set it per call, and the suite passes under a set marker | T1 acceptance |
| 2 | Folded: full `tool_input` with `command` replaced, raw-string slice, byte-for-byte tests | T2 item 2 |
| 3 | Folded: the live-file key deletion and plugin uninstalls join Geoff's after-merge command | Pre-flight, After merge |
| 4 | Folded, no fork: user scope only, and poplar's project-scope plugins go in the PR as found and not done, per the design's rule that a repo-side item rides that repo's pass | Pre-flight, Decisions |
| 5 | Folded: D2's PR line replaces the clock stop | header, Stops |
| 6 | Folded: on `fix`, apply and rerun once | T5 |
| 7 | Partly folded: `.get` read, no ceiling (waiting costs no turns), applied again at the merge. Refused as a launch-hold removal: the planner's launch prompt sets the hold | Pre-flight 1, Decisions |
| 8 | Folded: the conductor's removal step | After merge 5 |
| 9 | Folded: the contention rerun | Tasks preamble, Stops |
| 10 | Folded: the seven rules listed, and the quoted-rule probe added | T6 item 4, probe table |
| 11 | Folded: the marker is the parent pid, honored only for a live ancestor | T1 item 1 |
| 12 | Folded: the pull skips the conductor's row, and Geoff's command starts with a pull | After merge 1, Pre-flight |
| 13 | Folded, no fork: option (b), recorded as a design-stage planning miss | header |
| 14 | Folded: the two pre-commit tests move to `tests/test_pre_commit.py` | T8 item 1 |
| 15 | Folded: review, fix chain and backlog, then the gate on the final head; `verify` after the merge | T9 |
| 16 | Folded as a standing answer (Geoff sees stopped sessions in `claude agents`); no pre-launch step added | Stops |
| 17 | Folded: the laptop entry lists the plugin sign-in, and the drift lines are expected | T8 item 5, Hosts |
| 18 | Folded: sign in before removing the connector | Pre-flight |
| 19 | Folded: the flipped tests and fixtures named | T1, T3, T4 |
| 20 | Folded: the claim dropped | T7 |
| 21 | Folded: the two survivors named | T8 |
| 22 | Folded: the executor prompt renamed to `2026-11-10-pass-1-workstation-plan-prompt.txt` | header |
| 23 | Folded: the plan and both prompts are committed on the local branch before the hand-off | commit |
| 24 | Folded: T0 trims STATUS | T0 |
| 25 | Folded: the `theme-garden-passes` pair stays for its G2 close | T6 item 5, Decisions |
| 26 | Folded | header |
| 27 | Folded: the residual stated for the packet | Decisions |
| 28 | Folded as a standing answer: a pair's refused edit returns to the session | Stops |
| 29 | Folded: background `du`, a slash-anchored `pgrep` | T9 item 4 |
| 30 | Partly folded: the per-task read stays (`pass-core` "Gates" requires it for an `auth-data` task) and runs in the background beside T6 | T5 |
| 31 | Refused: the deny-rule lines ride the after-merge command Geoff runs anyway, at no added touch | Pre-flight |
| 32 | Refused: T0's push opens the draft PR before the pairs start | T0 |
| 33 | Refused: the design row lists it and Geoff approved the design; it is off the path | T4 |
