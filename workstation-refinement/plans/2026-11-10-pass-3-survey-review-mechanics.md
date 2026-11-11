Mechanics and feasibility review of `/var/home/glw907/Projects/initiatives/.claude/worktrees/workstation-refinement/workstation-refinement/plans/2026-11-10-pass-3-survey-plan.md` and its prompt, checked against Survey at `79efb98` (main == origin/main, clean). Everything below was checked by a command or a file read. I edited nothing.

## Findings, ranked by consequence

1. **blocker** (correctness). Prompt :11 against plan :125-126 and SA5 :161. The prompt arms `/loop` with no interval during stage 1 but never says to stop it when stage 1 ends. "Do not arm it while you wait" only rules out arming a new one.
   - Evidence: `unattended-work-guards.md:105-109` says a fallback tick "resumes at the first task whose acceptance fails". During the wait, T3's acceptance (version `1.7.0`) fails by definition.
   - Consequence: a tick can start T3, merging `origin/main` and bumping the version, before 1.6.0 has been released. That is the exact race the two-stage design exists to prevent.
   - Fix: add one line to the prompt's Stage 1 and to plan :126: "end the `/loop` (schedule no next wake-up) before sending 'content ready'; re-arm it when the stage-2 message arrives."

2. **fix** (correctness). T3 :132 resolves the changelog conflict by "keeping both sides' entries".
   - Evidence: `CHANGELOG.md:5-9`. `[Unreleased]` already holds the FRICTION line, and Pass 2b T5 (`2026-11-10-pass-2b-workstation-plan.md:189-190`) moves it into `[1.6.0]`.
   - Consequence: keeping both sides puts that line in both `[1.6.0]` and this pass's `[1.7.0]`. The acceptance never catches it.
   - Fix: take `origin/main`'s `CHANGELOG.md` and add only this pass's `## [1.7.0]` block. Accept on `git diff origin/main -- CHANGELOG.md` adding only that heading, its `### Changed`, and the one line. Add the release script's own probe, `awk -v v=1.7.0 '/^## \[/ { on = index($0, "[" v "]") } on' CHANGELOG.md | tail -n +2` non-empty (`scripts/release:15-16`).

3. **fix** (correctness). T2 acceptance :119-121 can pass vacuously.
   - Evidence: a probe on an empty file with `tellgrader --register reply` printed `"words": 0`, `"tells_per_1000_words": 0`, rc 0.
   - Consequence: an empty draft, or a subagent that returns a refusal, drags the new arm's mean down and passes the bar.
   - Fix: require each draft's `words` to be at least about 80 (40 for the commit), and strip any preamble or code fence before scanning. A draft under the floor is redrawn once.

4. **fix** (correctness). Several of T1's fifteen greps (:94-98) pass with their rule gone.
   - Evidence: `colon` matches 4 lines, including the em-dash paragraph's "use a colon" (:31-32) and "by a colon" in the two-headed rule (:59-60). `bullet` matches 2 lines, including the scaffold rule's "opening every bullet" (:56). So the setup-colon rule or the bullet rule can be cut and its grep still matches.
   - Fix: use `setup-colon` and `Bullet lists`.

5. **fix** (correctness). Several of T1's stated requirements have no check at all:
   - "keeps a rule for every tell it names today": the rhythm rule (:23-25, "vary sentence length"), the marketing/slop words rule (:70-74), and the code-comment standards line (:76-78) have no grep.
   - "keeps the date": `Geoff, 2026-10-07` appears twice (:45, :49) and nothing checks it.
   - "keeps the contrast-frame and role-names pairs": nothing checks them either.
   - Fix: add greps for `sentence length`, `marketing`, `Go Doc Comments`, `grep -c 'Geoff, 2026-10-07'` = 2, `not just a linter`, and `Everyone who signs in`. All of these match on the untouched tree.

6. **fix** (correctness). `scripts/gate` passing (T1 :101, T3 :137) proves nothing about this pass's file.
   - Evidence: `scripts/gate:6-17` runs only `scripts/build --check` and the cairn-audit theme-contrast rule. It never reads `writing-voice.md` or `CHANGELOG.md`.
   - Fix: keep the gate as a regression check, but stop counting it as acceptance evidence for T1.

7. **fix** (correctness). Estimate arithmetic, :11 against :142. Line 11 says the raw task figures sum to 36 and scale by 0.7 to 25. The listed figures (2+10+6+3+5) sum to 26 and are presented as the path. They are neither raw (≠36) nor 0.7×36 (=25.2).
   - Fix: state 26 as the path from the listed figures and drop the 36/0.7 sentence, or list the raw figures. The 50-minute ceiling is then twice 25 or 26; say which.

8. **fix** (optional). "Stage 1 ends when T1 and T2 are committed" (:123) and the prompt's "committing per task" (:14) don't fit T2. T2 writes nothing in the repo: its drafts go to `$CLAUDE_JOB_DIR/tmp` and its table goes in the PR body.
   - Fix: say T2's record is the PR body, with no commit.

9. **fix** (correctness). Close :186 runs `git branch -d` without first pulling the main checkout and without naming the branch.
   - Evidence: the existing worktrees' branches are `worktree-survey-pass-2` and `-3` (`git worktree list`), so EnterWorktree probably creates `worktree-refinement-3`.
   - Consequence: after a remote `--merge`, `-d` refuses as "not fully merged" until the local `main` is pulled. The design's "How each mechanism fails" says "after the pull".
   - Fix: name the branch, and add `git -C /var/home/glw907/Projects/survey pull --ff-only` before the removal.

10. **fix** (optional). T3 :130 allows "names another version to take", but its acceptance (:135-136) and the close (:183) hardcode `1.7.0`.
    - Fix: write `<version>` throughout, defaulting to 1.7.0.

11. **fix** (optional). T3 never runs `git fetch origin` before "merges `origin/main`". Fix: add it as the first command.

12. **note** (correctness). Not every stop has a standing answer:
    - SA1's second clock stop and SA4's conflict send one line to the conductor, but the conductor's reply isn't written. The design's SA1 says a path over twice the estimate goes to Geoff as a packet; the plan should say the conductor does that.
    - Unanswered: T0's gate failing on the untouched tree, a push or `gh pr create` refusal, and a subagent error in T2.

13. **note** (optional). SA3's 660 cap is a 10 percent rise, but it cites the design's SA2, which allows 20 percent (720). It does match the workstation plan's T10 check (≤660, `pass-3-workstation-plan.md:360-361`), so 660 is the right figure. The citation is what's wrong.

14. **note** (optional). Test validity of T2.
    - Evidence (output-styles docs, "How output styles work"): "Other subagents run their own system prompt, so styles don't change how they respond." So passing the style in the prompt is the right way to isolate the arms.
    - Limits: in real use the style sits in the system prompt, not the user turn. Both arms also load the global CLAUDE.md, which carries the core voice rules (em dash, overuse). The test can mainly catch a large regression; three drafts per arm is a coarse sample.
    - Mapping: tellgrader's check names (for example `connector-opener`) don't map one-to-one onto rule names, so SA2's "find the check whose count rose" needs that mapping.
    - Not verified: whether the Agent tool accepts an effort setting.

15. **note** (optional). The changelog date is set in stage 2, but the release runs after Geoff's approve, which may be another day. Keep a Changelog dates the release. Fix: the conductor re-dates the entry at merge if the day differs, or the plan accepts the stage-2 date.

16. **note** (optional). T0 :74 says "cut from `origin/main` at `79efb98` or later", but nothing checks it. Fix: add `git merge-base --is-ancestor 79efb98 HEAD`.

## Verified with no finding

- **Paths, lines, and commands:**
  - `wc -w` = 1021, and the frontmatter is lines 1-5.
  - #66's passages sit at `:64-65` and `:80-81`, and the garbled sentence at `:27`.
  - The negative grep prints 3 before the edit, and all fifteen strings match.
  - `scripts/gate`, `scripts/release`, and a tracked `package-lock.json` at 1.5.2 exist, and `package.json` has no version hooks.
  - `.claude/worktrees/x` is ignored (`.git/info/exclude:12`), and the push permission check prints `true`.
  - No Survey PR is open, and `claude agents` exists.
  - tellgrader takes the `reply` and `commit` registers and emits `tells_per_1000_words` and `counts`.
  - `approval-brief.md`, `unattended-work-guards.md`, `pass-core` "Clock stop" (`SKILL.md:249`), and `pass-score` (`:412`) all exist.
- **Design coverage:** matches the design's Survey files line (`specs/...:210`) and #66. `package-lock.json` is the only extra file, and `npm version` writes it anyway.
- **Stage ordering against workstation:** the workstation plan waits for PR-ready, not "content ready" (`pass-3-workstation-plan.md:46-47`), so it vendors after T3's merge.
- **Release preconditions:** satisfiable from a fresh clone (`SKILL.md:83`, `scripts/release:10-16`).
- **CI:** Survey has no `.github`, so no CI verdict applies.
- **Feasibility:** 600 words with two pairs kept is reachable (the Before/after block is 199 words, of which the two kept pairs are about 85).
- **Launch prompt against plan:** they agree everywhere except findings 1 and 8.

**Verdict:** the plan is close, but the stage-1 `/loop` left running is a blocker. Fold it before launch, together with the CHANGELOG resolution rule, the non-vacuous T2 bar, and the T1 check fixes.