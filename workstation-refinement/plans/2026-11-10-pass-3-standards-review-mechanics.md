# Pass 3, standards: plan review (mechanics)

One `standards:plan-reviewer` read of `2026-11-10-pass-3-standards-plan.md` against standards `main` at `155312a`, 2026-11-10. Dispositions: findings 1 to 12, 15, and 16 folded; 13 recorded in the plan for the pull request; 14 needs no action.

Mechanics review of `/var/home/glw907/Projects/initiatives/.claude/worktrees/workstation-refinement/workstation-refinement/plans/2026-11-10-pass-3-standards-plan.md` against standards `main` at 155312a. I edited nothing. I ran gate steps 1–4, 6 and 7 read-only on `main`, and all exit 0. I did not run `tests/scan-test.sh` because it writes a temp repo. A word count came from a scratch draft in `/tmp`, since removed.

## Findings, ranked

1. **fix** (correctness). Plan :19 and :22. The `Reviewed:` line sits at :19, above `## Pre-flight`. `claude-launch-guard` looks for it only inside that section: `/var/home/glw907/.local/bin/claude-launch-guard:132-135`, regex `^## Pre-flight\s*$(.*?)(?=^## |\Z)`. The guard also never finds this plan. It looks for a `docs/plans/*.md` path (`:31`) and this path has no `docs/`. Its fallback, the sibling named by swapping `-prompt.txt` for `.md` (`:123`), gives `2026-11-10-pass-3-standards.md`, which doesn't exist. So the guard silently passes this launch, and it would deny it if it ever found the plan. **Fix:** move the `Reviewed:` line under `## Pre-flight`. Optionally record that the guard can't see plans under `plans/`.

2. **fix** (correctness). Plan :255-257, standing answer 2, against plan :143-146. The third cut in standing answer 2 is "the erratum rule". T1's acceptance requires `erratum` to still grep. If that cut fires, T1 fails its own check. **Fix:** take the erratum rule out of the cut order, or say the grep drops with it. The cut is unlikely to fire: my scratch draft holding all twelve rules, the class table, the frontmatter and a four-row "Common mistakes" table came to 495 words by `wc -w`.

3. **fix** (correctness). Plan :193-194, T4's new sentence: "this skill runs only when one of them fails". That is wrong against `~/.claude/skills/maintenance-mode/SKILL.md`. Its :61-63 runs a full `standards:dependency-upgrade` sweep as the first task of any feature pass in that mode. Its :34-35 says only the routine updates are the exception. **Fix:** "A project its owner has put on a timed update schedule takes its routine updates on that schedule, outside this skill; a feature pass or a failed update there comes back to this skill." The pattern `timed update schedule` still matches.

4. **fix** (correctness). Plan :101-113, T1 drops `live-account`. Today `spec-plan-review/SKILL.md:32,41,92,113-114` gives a `live-account` pass the deepest review. `running-passes/SKILL.md:12` still defines the mark and keeps it after this pass. The design's table (design :229-235) lists only three classes. After T1, an `ordinary` run marked `live-account` gets no plan review, and nothing says so. **Fix:** add one sentence to T1, such as "a run marked `live-account` takes at least the `runner` read". If you would rather not set review depth for a live account by method, raise it as an **OWNER FORK**. The options are one read (recommended) or none.

5. **fix** (correctness). Plan :228-232, T6's test cases can pass on a wrong result.
 - The `plan-reviewer.md` at 1,301 words case checks only "exits 1". It would pass if the script exited 1 for another reason, such as the spec file missing from that case's tree.
 - The 501-line case would also pass if that tree lacked a capped file.
 - Neither the plan nor its acceptance runs the new test against the unchanged script, so nothing shows the test can fail.

 **Fix:**
 - Every failing case starts from the passing base tree, with both capped files present under `plugins/standards/...`. The script runs `find plugins` after `cd "$1"` (`scripts/check-skill-lines.sh:4,12`).
 - The 1,301 case also matches "1301 words (limit 1300)".
 - Add an acceptance step: the test fails when pointed at `origin/main`'s `check-skill-lines.sh`.

6. **fix** (correctness). Plan :278-285, the close. CI is watched once, before the review. The fix round then pushes a new head, and the plan never watches CI on it. Yet the final line must name "the CI verdict on that head". **Fix:** after the fix-round push, run `gh pr checks <n> -R glw907/standards --watch` again on the new head before marking ready. Also allow for `gh pr checks` printing "no checks reported" if it runs before the checks register.

7. **fix**. Plan :36-45, pre-flight. The run pushes a change to `.github/workflows/validate.yml` over HTTPS through gh's credential helper (`git config`: `!gh auth git-credential`). GitHub needs the token's `workflow` scope for that push. The pre-flight checks only `.permissions.push`, which is repo access. The scope is present today: `gh auth status` lists `'repo', 'workflow'`. **Fix:** add "`gh auth status` lists the `workflow` scope" as a pre-flight line.

8. **fix**. Plan :15 and the prompt. The launch command is never written out: the `claude --bg` line, its cwd, `--model sonnet`, the effort, and any `--add-dir`. The executor reads files outside its cwd: the plan and design in the initiatives worktree, and `~/.claude/docs/voice/approval-brief.md` and `unattended-work-guards.md`. **Fix:** write the full launch command in the plan, with its `--add-dir` set or a line saying reads outside cwd were probed without one.

9. **fix**. Plan :291-292, the merge. All three merge methods are enabled (`allow_merge_commit`, `allow_squash_merge` and `allow_rebase_merge` all true). `git branch -d` refuses a branch merged by squash or rebase. **Fix:** name `gh pr merge <n> -R glw907/standards --merge`, which matches the history (`155312a Merge pull request #17`).

10. **fix**. Prompt step 3 against plan :252-254. The prompt doubles `estimate=` "once". It doesn't say what happens when the hook fires a second time, and standing answer 1 covers only the 110-minute ceiling. The prompt also overrides `pass-core` "Clock stop" (`~/.claude/skills/pass-core/SKILL.md:249-262`, which says notify, write STATUS and wait), but the plan never mentions the clock file. **Fix:** in both plan and prompt, "on every stop line, rewrite `start=`, double `estimate=`, add a `## Decisions` line, and go on".

11. **note**. Plan :143-146. "A lost rule fails the check" is overstated. Six of the twelve rules have no grep token: page or less, no prose review, probe, new machinery, batched question, and the path-limited/never-commits rule. **Fix:** add tokens such as `page or less`, `prose`, `new machinery`, `batched`, `path-limited`. The trigger phrases T1 says the description keeps are also unchecked; add `grep -c 'review this spec'`.

12. **note**. Plan :116-132 against the current skill. All twelve rules are present today:
  - page or less: :36
  - no prose review: :22
  - report everything: :15-20
  - dispatch and save: :54-56
  - receiving-code-review and dispositions: :67-69
  - optional/correctness: :72-75
  - probe: :77
  - new machinery: :80
  - owner fork and `### Decide:`: :83-86
  - batched question: :33
  - erratum: :87
  - commits: :102-103

  The plan silently drops three: the unattended fold never stops to ask (:70), convergent findings fold once at the root (:75-76), and "a question with one clearly correct answer is not a fork" (:84-85). The first matters to an unattended planner. **Fix:** keep it as a thirteenth one-line rule. It fits; 495 words with it.

13. **note**. Plan :161, T2's arithmetic. The removed item is about 18 words and the new one about 38, so the file lands near 1,284 against a 1,300 cap. A later item of about 15 words passes without removing one. That falls short of design :246, "the cap check refuses an addition that removes nothing". It is the design's figure, so this is for the record only.

14. **note**. Plan :97-99 and pre-flight. Ten other worktrees hang off the standards checkout (`git worktree list`). Every origin branch is 0 commits ahead of `main`. Only `standards-wt/agent-first-3` is warm, with an untracked `plugins/standards/evals/results/`, and it touches no file this plan changes. No conflict.

15. **note**. Plan :236-242. Mode 100755 for the new test is stated only in the Outcome, not the acceptance; CI would catch a miss anyway. The T6 scratch-copy check (:240-241) duplicates the test's 601-word case, at about 2 minutes of over-ceremony. T4's `wc -l` under 500 can't fail (the file is 134 lines). Fold or drop them.

16. **note**. Commit messages and the PR body are public and outside `scripts/scan.sh`. The history scan uses `--format='commit %h'` with `-p`, so it reads only added diff lines. The prompt's public-repo sentence covers copying from the plan, but not names in commit messages. Optionally add "commit messages and the PR body name no personal host or person".

## By category

1. **Paths, lines and commands.**
 - Every quoted reference checks out: `plan-reviewer.md:3,53-56,62,83`, `running-passes/SKILL.md:49`, `criteria.md:8`, `dependency-upgrade/SKILL.md:24-27`, `THIRD-PARTY-NOTICES:124,126,156-158` and `tui-visual-verify/SKILL.md:25-26`.
 - The word counts are exact: 1,200 and 1,264.
 - `git check-ignore` exits 0, push permission is `true`, there are no open PRs, and `claude agents` exists.
 - The validator prints "Validation passed with warnings".
 - Problems: findings 1, 7, 8 and 9.
2. **Acceptance checks that can't fail.** Findings 5, 11 and 15. Every other "before" count matches the live tree: `runner` 0, `Reviewed:` 0, the forbidden-terms grep 10, T3's grep 2 hits, `vhs` in tui-visual-verify 2.
3. **Design coverage.** Every item on design :212 is covered and nothing extra is added. The gap the design leaves is finding 4.
4. **Twelve rules and the 600 cap.** All twelve are in the skill, and a full scratch draft is 495 words. Findings 2 and 12.
5. **`vhs-cli-demos` references.**
 - In the repo: only the skill's own files and `THIRD-PARTY-NOTICES:126-157`. `plugin.json`, `marketplace.json`, the README, the evals and CI name none, and no other file references its scripts. The plan misses nothing here.
 - Outside the repo: `~/.dotfiles/claude/.claude/tooling/vendored-skills.json:87-97`, which the workstation pass handles. `claude-tooling-sync verify` only prints standards-home entries (`:235-236`), so the gap between the two merges fails nothing. A historical mention remains in `~/Projects/cairn-cms/tool/docs/design/charm-v2-capabilities.md:497`; no action needed.
6. **Word-cap check and workflow fit.** The shape fits. The script already takes `$1` as the root and is 100755, and the new step slots in after "Check skill length" (`validate.yml:42-43`). Finding 5 covers what the test needs.
7. **Estimates, stops and prompt agreement.** The path adds up: 2+14+4+4+3+3+12+8 = 50, against the design's 55 and a 110 ceiling. The figures are plausible for Sonnet. Findings 2, 6 and 10.

**Verdict:** approve after the fixes. Findings 1–6 are one-line folds and nothing blocks; 4 can go to the owner as a fork instead.
