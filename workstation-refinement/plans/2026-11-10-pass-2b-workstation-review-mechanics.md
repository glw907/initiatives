# Pass 2b plan review: mechanics and feasibility

Target: `plans/2026-11-10-pass-2b-workstation-plan.md` at 3b528b5. I checked it against dotfiles c253f4d, the live approval-queue checkout, the Survey repo and the Claude Code docs. Each finding gives its severity, its tag and the plan line it concerns.

## Blockers

**1. The cutover can stop half-done, with no end and no way back (blocker, correctness, lines 236-255).**
- **What happens at step 4.** The pull makes the new guard live at once: `~/.local/bin/claude-merge-guard` is a symlink into the main checkout. From that moment no session can run a `gh pr merge`.
- **The gap after it.** The new allow rule and the new autoMode text stay off until Geoff runs the step 5 script. No time limit, check or reminder covers that wait. In that window `approval-queue merge` goes to the classifier with no entry describing it, so every repo's merges stop on both hosts.
- **The live settings file.** It does not change on a pull: `claude-tooling-sync` docstring lines 6-7 and `apply_settings` line 130 write it as a real file.
- **The earlier stop.** Step 2 makes the new command live (the bash CLI, plus the app build from 2a's `## Before merge` step 2) while the old skills stay until step 4. Step 3, the Survey merge and the public 1.6.0 release, is the most likely step to fail. "Stops at the first failure" then leaves the new command running with the old `approval-packet` skill, which uses the old packet form that 2a now refuses.
- **No rollback.** The plan has no standing answer for a failure at steps 3 to 6. The conductor can't edit settings, and it can't revert the guard as a direct change because that edit is not wording-only.
- **Fold, in three parts:**
  - (a) Change the settings only by adding, and do it before launch. Add `Bash(approval-queue merge *)` and the new autoMode sentence, and keep the old rule and line-466 entry. The docs show this is safe: "A blocking hook also takes precedence over allow rules" (https://code.claude.com/docs/en/permissions, "Extend permissions with hooks"). The old rule is dead once the guard denies every merge, and a rule for a subcommand that doesn't exist yet only meets a usage error. Geoff runs this additive change in the pre-launch packet's sitting. Removing the old rule and entry rides the next settings pass, recorded in `## Decisions`. The cutover then has no `[you]` step in the middle. This is pass-core's "Pre-flight": "move a step that waits on the pass's output earlier".
  - (b) Reorder the cutover: checks, then the Survey merge and release (they change nothing live, since the vendored copy sits in the workstation PR), then the approval-queue merge and build, then the workstation merge, pull and stow, run back to back.
  - (c) Add a standing answer for each step: Survey refused → nothing is live, so stop and write STATUS; failure after the approval-queue merge → finish the workstation merge at once, or tell Geoff now.

**2. The step 2 to 4 merges don't clear today's guard or the allow rule (blocker, correctness, lines 245-250).**
- **Step 2 is denied every time.** It runs `gh pr merge <n> --merge --match-head-commit <head>` with no `PREMERGE_DONE=<n>`, but 2a's PR carries a `## Before merge` section (2a plan lines 440-449). Today's guard refuses that: `claude-merge-guard:173-178`.
- **No `-R` on steps 2 and 3.** The conductor's working directory is not those repos, so the guard's `gh pr view <n>` reads the wrong repo (`claude-merge-guard:164`). That is backlog #67 itself.
- **The allow rule never matches.** Per the docs, "An allow rule won't match past an assignment of any other variable" (permissions, "Wrappers"). So `PREMERGE_DONE=<n> gh pr merge …` misses `Bash(gh pr merge * --match-head-commit *)` and goes to the classifier, which refused a queue-approved merge before (#50, `BACKLOG.md:18-19`).
- **Fold, in three parts:**
  - Write each command in full: `PREMERGE_DONE=<n> gh pr merge <n> -R glw907/approval-queue --merge --match-head-commit <head>`, `gh pr merge <n> -R glw907/survey --merge --match-head-commit <head>`, and `PREMERGE_DONE=<n> gh pr merge <n> -R glw907/workstation --merge --match-head-commit <head>`.
  - Add a standing answer for a classifier refusal. Line 466's first clause clears a merge when "Geoff's own message in this session … tells the session to merge", so the answer is for Geoff to type the instruction in the conductor session.
  - That points to the fork in finding 3.

## Major

**3. OWNER FORK: is the cutover attended? (major, correctness, lines 236-262).** Findings 1 and 2 both hit risks only Geoff can clear: #50's refusal, and a Survey release, which is a public surface the classifier may refuse. The options:
- (a) A short attended cutover. Geoff attaches to `conductor-approval-queue`, types "run the cutover", and stays about 15 minutes.
- (b) Unattended, with the standing answers from finding 1 and the full commands from finding 2, accepting a stop that may wait hours.
- (c) Geoff runs one cutover script himself, covering the merges, pulls, builds and stow.

Recommendation: (a), together with fold 1(a). The settings change then needs no step at cutover.

**4. The `#50` fold claim is wrong (major, correctness, lines 85, 124, 170).**
- **The doc already answers it.** Line 170 calls the `PREMERGE_DONE` match "unproven", but the doc passage quoted in finding 2 settles it: the prefix never matches an allow rule. Every merge with a `## Before merge` section still reaches the classifier under the new rule.
- **`land` has no rule.** `approval-queue land` gets no allow rule at all, so every D1 merge goes to the classifier under a new autoMode sentence the plan never quotes.
- **No probe.** No step checks the classifier against the new text.
- **Fold, in four parts:**
  - Reword the #50 verdict to a partial fold.
  - Quote the exact new autoMode sentence in the plan. It is a permission grant Geoff approves word for word.
  - Add a probe that cannot merge anything. Run a headless auto-mode session with the new settings (`--settings <copy>`) on `PREMERGE_DONE=1 approval-queue merge 00000000T000000-1` and on `approval-queue land glw907/workstation#<a closed PR> "probe"`. Read the classifier's verdict; the command itself refuses with exit 2.
  - **OWNER FORK:** add `Bash(approval-queue land *)`? (a) Yes: fewer classifier calls, with D1's judgment resting on the session. (b) No: the classifier stays a second check. Recommendation: (b) for now, revisited with the probe's result.

**5. The deny-all guard breaks live run sheets and conductor prompts waiting to launch (major, correctness, lines 87 and 32-33).**
- **The run sheets.** The three autoMode entries authorize bare `gh pr merge`: `settings.json:470`, `:475` (theme-garden) and `:479` (setup-tooling). After cutover the guard denies them, and the replacement `approval-queue land` is not named in those entries. Line 479's sheet covers auth-data PRs, which the new D1 sentence excludes, so those merges are lost.
- **The launch hold is too narrow.** It checks only sessions in a working state. `claude agents --json` shows `cairn-cms-setup-tooling-3b working` and `cairn-cms-theme-garden-3-design done`. Ten committed conductor prompts dated after 2026-11-01 name `gh pr merge`, including theme-garden-3, cairn-setup day-conductor-2 and phonebook.
- **OWNER FORK, the options:**
  - (a) Hold the cutover in step 1 until each of the three initiatives closes or its conductor confirms no merge is pending.
  - (b) The settings change rewrites the command form in those three entries to `approval-queue land <owner/repo#n> <claim>` and leaves their scope alone.
  - (c) Accept the breakage and file items.
- **Recommendation:** (a) as the default, with (b) if any of the three runs past a set date.
- **Either way.** Step 1 also greps the committed launch prompts that STATUS files name as next, and lists each one that names `gh pr merge` in the close packet.

**6. The settings script contradicts itself and is unsafe to rerun (major, correctness, lines 163-172 and 111-112).**
- **Refuse or no-op.** T2 refuses "when either target is missing", but CT step 5 wants "a second run changes nothing". After a first run the old rule is gone, so a rerun refuses. If the push or `apply` failed after the commit, Geoff's retry is refused and the live file never updates.
- **Where it commits.** It commits in the main checkout while other sessions may be live there; `dotfiles-refinement-1-plan` is working in `~/.dotfiles` right now. That breaks pass-core "Direct changes".
- **Push and apply.** It doesn't handle a rejected push when main has moved. `apply` reads `~/.dotfiles/claude/.claude/settings.json` (`claude-tooling-sync:87`), so the main checkout must hold the new file first.
- **Fold.** Detect three states: old (edit), new (skip the edit and still push and apply), and mixed or duplicated (refuse with the name of the target). Refuse when `claude agents --json` shows a live session in `~/.dotfiles`. Fetch and fast-forward before committing. Test each state. Finding 1's fold shrinks all of this to an additive edit.

**7. No host statement (major, correctness, whole plan; pass-core "Hosts and workstation config").**
- **What thinkpad-x1 gets.** It updates through `workstation-sync`, which fast-forwards both repos and runs `claude-tooling-sync apply`. So it gets the new guard, skills and settings within a day.
- **The rebuild it never gets.** `workstation-sync` runs `npm ci` only when the repo-root `package-lock.json` changes (`workstation-sync` lines ~84-86 of the forward function). The app lives in the `approval-queue/` subdirectory. The CLI builds only when `build/index.js` is missing (`bin/.local/bin/approval-queue:831`). So thinkpad keeps the old app build under the new CLI.
- **The worse case.** If `forward` leaves one repo alone (a live session or a dirty tree) and pulls the other, thinkpad gets the new guard with the old CLI. That host then has no merge path at all.
- **Fold.** Add a "Hosts" section:
  - pavilion: the cutover.
  - thinkpad-x1: a `[you]` or next-session step: `git -C ~/Projects/approval-queue pull --ff-only`, `npm ci --prefix approval-queue`, `npm run build --prefix approval-queue`, `pkill -f 'approval-queue/[b]uild'`, then a check that `approval-queue merge` with no id exits 2, before any session on thinkpad merges.
  - Also file an approval-queue backlog item so `workstation-sync` or the CLI rebuilds a stale build.

**8. T3's acceptance needs T5's output (major, correctness, lines 157, 184, 206).** T3's acceptance runs CT steps 2 and 3, which need "the register's writer section" or `references/writer-brief.md`. T5 writes those, and T5 runs after Pair B. Fold: run T5 in Pair A alongside T1, before T3, or move T3's CT acceptance into CT. The path doesn't change if T5 pairs with T1.

**9. Standing answers 2 and 3 contradict each other (major, correctness, lines 214-217).**
- **The conflict.** Answer 2 says T3 may not escalate. Answer 3 has a T3 fact-file refusal "escalate in the PR" after three rounds. That is also a count cap ending the line, which the workstation lens forbids.
- **Fold.** After each round, trace the refusal's cause:
  - a 2a `--check` defect → answer 4's path, relayed through the conductor;
  - a gap in the skill → fix it with no round cap;
  - a cause that is never traced → a clock stop and STATUS.

**10. T5's yes-branch writes and the cutover's release are outside "Permissions checked" (major, correctness, lines 58-65 and 186-195).**
- **What the precedent covers.** It covers skill edits in the dotfiles worktree (autoMode entry 1).
- **What it doesn't cover:**
  - a background executor editing and pushing `glw907/survey`'s `skills/survey/**`, a loaded skill that Self-Modification covers;
  - `gh pr create -R glw907/survey`;
  - the conductor's `scripts/release 1.6.0` (a public tag and GitHub release) from a background session.
- **Fold, in three parts:**
  - Name the Survey worktree path.
  - Prove the edit-and-push path in one `claude --bg` probe, or give a `[you]` item.
  - Put the release under the attended cutover from finding 3 or a pre-asked permission. A known-good path is still needed so the release is not the step that fails first.

**11. The register change can break 2a's gate and CLI (major, correctness, T5 and CT).**
- **What reads the live register.** approval-queue reads it: `approval-queue/src/lib/brief.ts:8` (`REGISTER_PATH`), `bin/.local/bin/approval-queue:248`, and `tests/approval-queue.test.sh:255-260` (`check_register`).
- **What 2a assumes.** 2a moves the packet exemplars into fixtures (2a plan line 311). Nothing in 2b checks that the rewritten register still satisfies whatever 2a keeps reading, such as PR-body brief rules and word targets.
- **Fold.** Add CT step 6: in the scratch clone, run 2a's gate with `REGISTER=<worktree>/claude/.claude/skills/survey/writing/approval-brief.md` (or the no-ruling file). List those three files in the dependency map.

**12. The no-ruling branch is incomplete (major, correctness, lines 197-200).** What is missing:
- (a) Survey `SKILL.md:82,84` still names `gh pr merge`. The next monthly review, the one meant to fix the register, runs that procedure and hits the guard. File a Survey backlog item with those lines.
- (b) The old packet contract and exemplars stay live at `~/.claude/docs/voice/approval-brief.md`, and pass-core line 39 sends sessions there. The design says the brief "is not added to" the old rules (design lines 223-226). T3's skill must say that the register's packet sections no longer apply.
- (c) `approval-brief.md:524` ("A permission rule allows `gh pr merge * --match-head-commit *`") becomes false. Note it in the same item.
- (d) CT step 2's wording, "names … the register's writer section", needs a no-ruling form.
- (e) Outcome line 95 ("the two Survey skill lines") goes unmet. Say so.
- (f) Drop T5's 28 minutes from the path, or re-estimate the 5-minute reference file.

**13. The new Survey step 3 and 5 text is not specified (major, correctness, line 189).** Under the new form, `approval-queue merge <id>` merges in fact-file order. It stops with exit 2 at the workstation PR's `## Before merge` section, after merging the Survey PR (2a "merge", lines 149-154). The release has to fall between the two merges. Fold: write the text.
- Step 3: `approval-queue merge <id>` merges the Survey PR and stops at the workstation PR with exit 2. That is expected.
- Step 4: the release.
- Step 5: `PREMERGE_DONE=<n> approval-queue merge <id>`, which is classifier-cleared per finding 4.

## Minor

**14. T2's test never runs in the gate (minor, correctness, line 169).** `scripts/check.sh:58-76` lists each `tests/*.test.sh` by name. Fold: add `scripts/check.sh` to T2's files, with a `run` line.

**15. The guard's test cases (minor, optional, line 146).** It is still a slip guard, but now the only barrier, so add cheap tests:
- Denied: `timeout 60 gh pr merge 5`, `command gh pr merge 5`, `$(gh pr merge 5)`, and a `gh api -X PUT repos/<r>/pulls/<n>/merge`.
- Allowed: `approval-queue land glw907/x#1 "Deny gh pr merge"` and `git commit -m "… gh pr merge …"`.
- Say whether `mask` is copied or imported. A shared module is a second file, which the workstation's tool-language rule cares about.

**16. Step 6 overstates its check (minor, correctness, line 254).** Piping JSON to `claude-merge-guard` tests the script, not "the live hook". Fold: reword it, and add `claude-tooling-sync verify` and a read of the autoMode entry in the live file.

**17. Step 1's "no live session" (minor, correctness, line 241).** `claude agents --json` keeps sessions that are done (for example `conductor-dotfiles done`). Fold: name the states that count as live (working, busy, blocked).

**18. CT step 2's fixture has no PRs (minor, correctness, lines 105-109).** `--check` checks claim ranges against a snapshot of real PRs (2a "snapshot"). Fold: name two real PRs, for example `glw907/workstation#223` and `#224`, after confirming that 2a's `snapshot` and `--check` accept merged PRs. If they don't, the step can't run.

**19. The scratch clone's CLI uses Geoff's live queue (minor, correctness, lines 137-139).** It defaults to `${XDG_STATE_HOME:-$HOME/.local/state}/approval-queue` (`bin/.local/bin/approval-queue:14`). Fold: run every scratch call through a wrapper in `$CLAUDE_JOB_DIR/tmp` that exports a temp `XDG_STATE_HOME`. That also avoids inline assignments, which 2a forbids.

**20. The cutover has no clock estimate (minor, optional, lines 208-209).** It includes two merges, a release, a build and a restow. Fold: estimate it and count it in the close.

**21. The credential pre-flight only reads (minor, correctness, line 77).** `gh auth status` only reads. Fold: also check `repo` scope push access to `glw907/workstation` and `glw907/survey`: `gh api repos/glw907/survey --jq .permissions.push` prints true.

**22. T4's D1 wording drops a condition (minor, correctness, lines 177-178).** It omits the design's third condition: a `## Before merge` step also requires a close packet (design lines 115-118). Fold: add it.

**23. An unreleased Survey change ships in 1.6.0 (minor, optional).** `origin/main` already carries a one-line change to `skills/survey/SKILL.md` since v1.5.2 (`git diff --stat v1.5.2 origin/main -- skills/survey`). Fold: name it in the Survey PR and the workstation PR.

**24. The guard departs from the plans without a record (minor, optional, line 81).** Refinement plan step 2 has the guard deny "a bare `gh pr merge` that has no approve line or digest marker", and the design's step 6 names "the guard's digest marker". Denying every merge drops both. Fold: record the departure, with `land` as the replacement, in `## Decisions`.

**25. Who types `!`, and how the conductor learns it ran (minor, correctness, lines 54-56 and 251-252).** The conductor is a background session, so Geoff must attach to it to type `!`, or run the script in Ptyxis, and the plan doesn't say how the conductor waits. Fold: name the session, and have the conductor watch `origin/main` for the script's commit subject. Finding 1 removes this step entirely.

**26. The cairn-cms backlog item comes too late (minor, optional, lines 256-260).** Filed at cutover step 7, it arrives after the forms are already refused. `cairn-writing-docs/references/review.md:48,80,100` and `evals/cycle-prompt.txt:110` are live now. Theme-garden's autoMode entry (`settings.json:474`) also lets that initiative edit `cairn-writing-docs/**`. Fold: file it at launch and flag the shared file.

## Over-ceremony

**27. T2 is the costliest ceremony (minor, optional).** It is a one-shot script, a permanent gate test, a direct push from Geoff's shell, and a `[you]` wait in the middle of the cutover: 14 minutes of path, plus findings 6 and 14, plus the window in finding 1. Fold 1(a), the additive edit before launch with removal deferred (safe because the hook takes precedence over allow rules), replaces all of it.

## Checked and sound

- The path arithmetic.
- The backlog item numbers, which match `BACKLOG.md`.
- The grep acceptances fail on the unchanged tree: `approval-packet/SKILL.md` has 3 matching lines and pass-core has `gh pr merge` at line 322.
- `workstation` main has no protection and no rulesets, so a direct push works.
- `model: fable` dispatch is established (`claude/.claude/docs/fable-post-cutoff-system.md:27`).
- The guard is a symlink, so it is live on pull.
- 2a's `packet --check` runs `.ts` under node with no build.
